import prisma, { ensurePrismaConnection, registerPrismaShutdown } from '@project/database';

let connected = false;

export async function bootstrap(): Promise<void> {
  if (!connected) {
    await ensurePrismaConnection();
    registerPrismaShutdown();

    const handleFatalError = async (error: unknown) => {
      console.error('API encountered an unrecoverable error:', error);
      try {
        await prisma.$disconnect();
      } finally {
        process.exit(1);
      }
    };

    process.once('unhandledRejection', (reason) => {
      void handleFatalError(reason);
    });

    process.once('uncaughtException', (error) => {
      void handleFatalError(error);
    });

    connected = true;
  }

  console.log('API bootstrap completed. Prisma client is ready.');
}

if (import.meta.url === `file://${process.argv[1]}`) {
  bootstrap().catch((error) => {
    console.error('Failed to bootstrap API:', error);
    process.exit(1);
  });
}
