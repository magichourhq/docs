const { createHash } = require("node:crypto");
const { EventEmitter } = require("node:events");
const { readFile, writeFile } = require("node:fs/promises");
const { makeWorkerUtils, runOnce } = require("graphile-worker");

const imagePath = "output/magic-hour-image.png";
const resultPath = "output/graphile-image.json";
const task = "recover_magic_hour_image";

async function main() {
  const connectionString = process.env.DATABASE_URL;
  if (!connectionString) {
    throw new Error("Set DATABASE_URL for a dedicated local PostgreSQL database.");
  }

  const projectId = process.env.MAGIC_HOUR_IMAGE_PROJECT_ID;
  if (!projectId || !/^[a-zA-Z0-9]+$/.test(projectId)) {
    throw new Error("Set MAGIC_HOUR_IMAGE_PROJECT_ID to the recovered image project.");
  }

  const utils = await makeWorkerUtils({ connectionString });
  let job;
  try {
    await utils.migrate();
    job = await utils.addJob(task, { projectId }, { maxAttempts: 1 });
  } finally {
    await utils.release();
  }

  const events = new EventEmitter();
  let completed = false;
  events.on("job:success", ({ job: result }) => {
    if (result.id === job.id) completed = true;
  });

  await runOnce({
    connectionString,
    concurrency: 1,
    events,
    taskList: {
      [task]: async ({ projectId: queuedProjectId }, { job: runningJob }) => {
        if (queuedProjectId !== projectId) {
          throw new Error("The queued project does not match this checkout.");
        }
        const png = await readFile(imagePath);
        const result = {
          jobId: runningJob.id,
          projectId,
          imagePath,
          bytes: png.length,
          sha256: createHash("sha256").update(png).digest("hex"),
        };
        await writeFile(resultPath, JSON.stringify(result, null, 2) + "\n", { flag: "wx" });
      },
    },
  });
  if (!completed) throw new Error("The image recovery job did not complete.");
  console.log(resultPath);
}

main().catch(() => {
  console.error("Graphile Worker could not verify the recovered image.");
  process.exitCode = 1;
});
