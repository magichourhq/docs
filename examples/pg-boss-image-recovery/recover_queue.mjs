import { createHash, randomUUID } from "node:crypto";
import { spawnSync } from "node:child_process";
import { closeSync, openSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import { setTimeout as sleep } from "node:timers/promises";
import { PgBoss } from "pg-boss";

const queue = "magic-hour-image-recovery";

function recoverImage(projectId) {
  if (projectId !== process.env.MAGIC_HOUR_IMAGE_PROJECT_ID) {
    throw new Error("Job project does not match the worker scope.");
  }
  closeSync(openSync("project-read-started", "wx", 0o600));
  const child = spawnSync("/usr/bin/python3", ["../bentoml/recover_magic_hour.py"], {
    env: { ...process.env, MAGIC_HOUR_IMAGE_PROJECT_ID: projectId },
    timeout: 50_000,
    stdio: "ignore",
  });
  if (child.status !== 0) throw new Error("Magic Hour recovery needs reconciliation before retry.");
  const path = "output/magic-hour-image.png";
  const data = readFileSync(path);
  return { project_id: projectId, path, bytes: data.length,
           sha256: createHash("sha256").update(data).digest("hex") };
}

async function finishedJob(boss, id) {
  const deadline = Date.now() + 65_000;
  while (Date.now() < deadline) {
    const job = await boss.getJobById(queue, id);
    if (!job) throw new Error("Job was not found.");
    if (job.state === "completed") {
      return { id: job.id, state: job.state, data: job.data,
               retry_limit: job.retryLimit, retry_count: job.retryCount,
               output: job.output, completed_at: job.completedOn };
    }
    if (job.state === "failed" || job.state === "cancelled") {
      throw new Error("The job ended without a saved output.");
    }
    await sleep(500);
  }
  throw new Error("The job did not complete within the time limit.");
}

async function main() {
  const [action, id] = process.argv.slice(2);
  if (!["submit", "work", "result"].includes(action) || !id) {
    throw new Error("Use submit <project>, work <job-id>, or result <job-id>.");
  }
  const boss = new PgBoss({
    host: resolve("socket"),
    port: 5432,
    user: "postgres",
    database: "postgres",
    password: readFileSync("postgres-password", "utf8").trim(),
  });
  boss.on("error", error => console.error("pg-boss background error:", error.name));
  await boss.start();
  try {
    if (action === "submit") {
      await boss.createQueue(queue, { retryLimit: 0, expireInSeconds: 60 });
      const jobId = await boss.send(queue, { project_id: id }, { id: randomUUID(), retryLimit: 0 });
      if (!jobId) throw new Error("No job was accepted.");
      console.log(JSON.stringify({ id: jobId, state: "submitted" }));
      return;
    }
    if (action === "work") {
      await boss.work(queue, { batchSize: 1, pollingIntervalSeconds: 0.5 },
        async ([job]) => recoverImage(job.data.project_id));
    }
    console.log(JSON.stringify(await finishedJob(boss, id)));
  } finally {
    await boss.stop({ graceful: true });
  }
}

main().catch(error => {
  console.error("pg-boss workflow stopped:", error.name, error.code || "");
  process.exitCode = 1;
});
