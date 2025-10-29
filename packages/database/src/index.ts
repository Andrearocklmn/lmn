import { PrismaClient } from '@prisma/client';

type ShutdownSignal = NodeJS.Signals;

declare global {
  // eslint-disable-next-line no-var
  var __prismaClient: PrismaClient | undefined;
}

const globalForPrisma = globalThis as typeof globalThis & {
  __prismaClient?: PrismaClient;
};

const createClient = () =>
  new PrismaClient({
    log:
      process.env.NODE_ENV === 'production'
        ? ['error']
        : ['info', 'warn', 'error'],
  });

export const prisma = globalForPrisma.__prismaClient ?? createClient();

if (process.env.NODE_ENV !== 'production') {
  globalForPrisma.__prismaClient = prisma;
}

let shutdownHooksRegistered = false;

export function registerPrismaShutdown(signals: ShutdownSignal[] = ['SIGINT', 'SIGTERM']): void {
  if (shutdownHooksRegistered) {
    return;
  }

  shutdownHooksRegistered = true;

  const handle = async (signal: ShutdownSignal) => {
    try {
      await prisma.$disconnect();
    } finally {
      process.exit(0);
    }
  };

  for (const signal of signals) {
    process.once(signal, () => void handle(signal));
  }
}

export async function ensurePrismaConnection(): Promise<void> {
  await prisma.$connect();
}

export default prisma;
