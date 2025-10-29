# syntax=docker/dockerfile:1.4

FROM node:20-alpine AS base
WORKDIR /usr/src/app

COPY package.json pnpm-workspace.yaml turbo.json tsconfig.base.json ./
COPY apps ./apps
COPY packages ./packages

RUN corepack enable \
  && pnpm install --filter @acme/api... --frozen-lockfile=false \
  && pnpm --filter @acme/api build

EXPOSE 4000
CMD ["node", "apps/api/dist/main.js"]
