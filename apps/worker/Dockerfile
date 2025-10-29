# syntax=docker/dockerfile:1.4

FROM node:20-alpine AS base
WORKDIR /usr/src/app

COPY package.json pnpm-workspace.yaml turbo.json tsconfig.base.json ./
COPY apps ./apps
COPY packages ./packages

RUN corepack enable \
  && pnpm install --filter @acme/worker... --frozen-lockfile=false \
  && pnpm --filter @acme/worker build

CMD ["node", "apps/worker/dist/index.js"]
