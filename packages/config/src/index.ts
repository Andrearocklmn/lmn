import { z } from 'zod';

const envSchema = z.object({
  NODE_ENV: z.enum(['development', 'test', 'production']).default('development'),
  DATABASE_URL: z
    .string()
    .default('postgresql://postgres:postgres@localhost:5432/acme'),
  REDIS_URL: z.string().default('redis://localhost:6379'),
  NEXTAUTH_SECRET: z.string().optional(),
  STRIPE_SECRET_KEY: z.string().optional(),
  S3_ENDPOINT: z.string().optional(),
  S3_ACCESS_KEY_ID: z.string().optional(),
  S3_SECRET_ACCESS_KEY: z.string().optional(),
  SENTRY_DSN: z.string().optional(),
});

export type AppEnv = z.infer<typeof envSchema>;

let cachedEnv: AppEnv | null = null;

export function loadEnv(overrides: Partial<Record<keyof AppEnv, string>> = {}): AppEnv {
  if (!cachedEnv) {
    const parsed = envSchema.parse({
      ...process.env,
      ...overrides,
    });

    cachedEnv = parsed;
  }

  return cachedEnv;
}

export function isDevelopment(env: AppEnv = loadEnv()) {
  return env.NODE_ENV === 'development';
}

export function isProduction(env: AppEnv = loadEnv()) {
  return env.NODE_ENV === 'production';
}
