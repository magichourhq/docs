import { execFile } from "node:child_process";
import { createHash, randomUUID } from "node:crypto";
import { readFile } from "node:fs/promises";
import { promisify } from "node:util";
import { Job, Queue, QueueEvents, Worker } from "bullmq";

const run = promisify(execFile);
const name = "magic-hour-image";
const connection = {
  path: new URL("./redis/broker.sock", import.meta.url).pathname,
  maxRetriesPerRequest: null,
};

async function recover() {
  await run("/usr/bin/python3", ["recover_magic_hour.py"], {
    env: {
      MAGIC_HOUR_API_KEY_FILE: process.env.MAGIC_HOUR_API_KEY_FILE,
      MAGIC_HOUR_IMAGE_PROJECT_ID: process.env.MAGIC_HOUR_IMAGE_PROJECT_ID,
    },
    timeout: 45000,
  });
  const data = await readFile("output/magic-hour-image.png");
  return { bytes: data.length, sha256: createHash("sha256").update(data).digest("hex") };
}

const queue = new Queue(name, { connection });
const command = process.argv[2];
try {
  if (command === "submit") {
    const job = await queue.add("retrieve-existing-image", {}, {
      jobId: randomUUID(),
      attempts: 1,
    });
    console.log(JSON.stringify({ id: job.id, state: await job.getState() }));
  } else if (command === "worker") {
    const id = process.argv[3];
    const job = await Job.fromId(queue, id);
    if (!job || await job.getState() !== "waiting") {
      throw new Error("Expected an existing waiting job");
    }
    const events = new QueueEvents(name, { connection });
    try {
      await events.waitUntilReady();
      const worker = new Worker(name, recover, { connection });
      try {
        const result = await job.waitUntilFinished(events, 55000);
        console.log(JSON.stringify({ id, state: await job.getState(), result }));
      } finally {
        await worker.close();
      }
    } finally {
      await events.close();
    }
  } else if (command === "read") {
    const id = process.argv[3];
    const job = await Job.fromId(queue, id);
    if (!job || await job.getState() !== "completed") {
      throw new Error("Expected an existing completed job");
    }
    console.log(JSON.stringify({ id, state: await job.getState(), data: job.data, result: job.returnvalue }));
  } else {
    throw new Error("Use submit, worker <id>, or read <id>");
  }
} finally {
  await queue.close();
}
