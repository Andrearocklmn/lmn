import 'reflect-metadata';
import { NestFactory } from '@nestjs/core';
import { ValidationPipe } from '@nestjs/common';
import { AppModule } from './app.module';
import { loadEnv } from '@acme/config';
import { createLogger } from '@acme/utils';

const logger = createLogger('api');

async function bootstrap() {
  const app = await NestFactory.create(AppModule, { cors: true });

  app.useGlobalPipes(
    new ValidationPipe({
      whitelist: true,
      transform: true,
      transformOptions: { enableImplicitConversion: true },
    }),
  );

  const env = loadEnv();
  const port = Number(process.env.API_PORT ?? 4000);
  const prefix = process.env.API_GLOBAL_PREFIX ?? 'api';

  app.setGlobalPrefix(prefix);

  await app.listen(port);
  logger.info(`API running at http://localhost:${port}/${prefix}`);
  logger.info(`Database: ${env.DATABASE_URL}`);
}

bootstrap().catch(error => {
  logger.error('Failed to bootstrap API', error);
  process.exit(1);
});
