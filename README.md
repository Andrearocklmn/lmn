# Streaming Platform Monorepo

This repository provides the foundations for a streaming application, centred around a shared Prisma database package that models authentication, subscriptions, a media catalog, and user interactions.

## Prerequisites

- [Node.js](https://nodejs.org/) 18 or newer
- [pnpm](https://pnpm.io/) 8 or newer
- A PostgreSQL instance accessible through `DATABASE_URL`

## Getting Started

1. Install dependencies:

   ```bash
   pnpm install
   ```

2. Copy the environment template and update the values for your setup:

   ```bash
   cp .env.example .env
   ```

3. Apply the initial Prisma migration:

   ```bash
   pnpm prisma migrate dev --name init
   ```

4. Generate the Prisma client (also handled automatically by `migrate dev`):

   ```bash
   pnpm prisma generate
   ```

5. Seed the database with demo data:

   ```bash
   pnpm db:seed
   ```

The seed script provisions 20 titles (a mix of original films and series), associated seasons and episodes, playback assets with audio/subtitle tracks, core metadata, and a demo user with multiple profiles and subscription history.

## Project Layout

```
.
├── apps
│   └── api                # API bootstrap wiring Prisma client startup/shutdown
├── packages
│   └── database           # Shared Prisma client, schema, migrations, and seed
├── pnpm-workspace.yaml    # Workspace configuration for pnpm
└── README.md
```

- `packages/database`: Contains the Prisma schema, migrations, seed script, and a reusable Prisma client with graceful shutdown helpers.
- `apps/api`: Minimal bootstrap that demonstrates consuming the shared Prisma client and registering shutdown hooks.

## Useful Commands

All Prisma-related commands are proxied through the root `package.json` and executed inside the shared database package:

- `pnpm prisma generate` – generate the Prisma client
- `pnpm prisma migrate dev` – apply migrations to the development database
- `pnpm db:seed` – populate the database with sample users and catalog data

You can also run the API bootstrap locally:

```bash
pnpm --filter @project/api start
```

This connects to the database using the shared Prisma client and registers graceful shutdown handlers for `SIGINT` and `SIGTERM`.

## Environment Variables

- `DATABASE_URL`: Connection string for the primary PostgreSQL database.
- `SHADOW_DATABASE_URL`: Optional connection string for Prisma shadow database operations during migrations.

## Next Steps

The schema supports multi-profile accounts, watchlists, playback tracking, recommendations, and rich asset metadata. Future services (web, worker, API) can import `@project/database` for consistent access to the Prisma client and schema types.
