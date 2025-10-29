import { Queue, Worker } from 'bullmq';
import { loadEnv } from '@acme/config';
import { createLogger, sleep } from '@acme/utils';

const logger = createLogger('worker');

const env = loadEnv({
  REDIS_URL: process.env.REDIS_URL ?? 'redis://localhost:6379',
});

const redisUrl = new URL(env.REDIS_URL);

const connection = {
  connection: {
    host: redisUrl.hostname,
    port: Number(redisUrl.port || 6379),
    password: redisUrl.password || undefined,
  },
};

const queueName = process.env.QUEUE_NAME ?? 'acme-jobs';

const queue = new Queue(queueName, connection);

const worker = new Worker(
  queueName,
  async job => {
    logger.info(`Processing job: ${job.name}`, job.data);
    await sleep(500);
    return { status: 'completed' };
  },
  connection,
);

worker.on('completed', job => {
  logger.info(`Job completed: ${job.id}`);
});

worker.on('failed', (job, err) => {
  logger.error(`Job failed: ${job?.id}`, err);
});

async function bootstrap() {
  logger.info('Worker ready', { queue: queueName, redis: env.REDIS_URL });
  if (process.env.SEED_EXAMPLE_JOB === 'true') {
    await queue.add('example', { timestamp: Date.now() });
    logger.info('Seeded example job');
  }
}

bootstrap().catch(error => {
  logger.error('Failed to bootstrap worker', error);
  process.exit(1);
});
