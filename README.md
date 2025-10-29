# Acme Monorepo

Welcome to the Acme monorepo. This repository is powered by [Turborepo](https://turbo.build/repo) and [pnpm](https://pnpm.io/) and contains the core applications and shared packages that make up the Acme platform.

## Project Structure

```
.
├── apps/
│   ├── api/        # NestJS API service
│   ├── web/        # Next.js 14 web application (App Router)
│   └── worker/     # Node.js TypeScript worker
├── packages/
│   ├── config/     # Shared runtime configuration helpers
│   ├── tsconfig/   # Shared TypeScript configurations
│   ├── ui/         # Reusable React UI components
│   └── utils/      # Shared utility functions
├── .github/        # CI workflows
├── docker-compose.yml
├── turbo.json
└── pnpm-workspace.yaml
```

## Getting Started

### Prerequisites

- [Node.js 20.x](https://nodejs.org/)
- [pnpm 8.x](https://pnpm.io/installation)
- [Docker](https://www.docker.com/) (for local infrastructure)

### Installation

```bash
pnpm install
```

### Environment Variables

Copy the example environment file and adjust the values as needed.

```bash
cp .env.example .env.local
```

Refer to `.env.example` for all required variables for each service.

### Run Local Infrastructure

Start supporting services (Postgres, Redis, MinIO, Mailhog) via Docker Compose:

```bash
docker-compose up -d
```

To stop and remove containers, run:

```bash
docker-compose down
```

### Development Scripts

- `pnpm dev` – run development servers for all apps in parallel via Turborepo
- `pnpm lint` – run ESLint across the workspace
- `pnpm test` – execute unit tests (currently placeholder commands)
- `pnpm build` – production builds for all apps and packages
- `pnpm format` – format files with Prettier

You can scope commands to a specific package or app using pnpm filters, for example:

```bash
pnpm --filter @acme/web dev
```

### Dev Containers

A [Dev Container](https://containers.dev/) configuration is provided at `.devcontainer/devcontainer.json`. Open the repository in VS Code and run "Reopen in Container" to get a fully provisioned development environment with pnpm and Docker CLI ready to use.

### Husky Git Hooks

This repository enforces linting and commit message conventions via Husky:

- `pre-commit` runs `lint-staged` to format and lint staged files.
- `commit-msg` runs Commitlint to ensure Conventional Commit messages.

Hooks are automatically installed via the `prepare` script when dependencies are installed.

### Continuous Integration

GitHub Actions workflow (`.github/workflows/ci.yml`) installs dependencies, runs linting, tests, and build checks on every push and pull request.

### Troubleshooting

- Ensure Docker services are healthy (`docker ps`) before running the applications.
- If pnpm cannot find the correct Node version, ensure you're using Node.js 20.x or set up a version manager like [fnm](https://github.com/Schniz/fnm) or [nvm](https://github.com/nvm-sh/nvm).
- Reset the workspace cache if builds behave unexpectedly:

  ```bash
  pnpm dlx turbo prune --scope=@acme/web
  ```

## License

MIT © Acme
