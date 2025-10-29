'use client';

import Link from 'next/link';
import { Button } from '@acme/ui';

export default function HomePage() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center gap-6 bg-slate-50 p-12 text-center text-slate-900">
      <h1 className="text-4xl font-bold">Welcome to the Acme Monorepo</h1>
      <p className="max-w-xl text-base text-slate-600">
        This Next.js application is part of a Turborepo-powered workspace. Explore the worker and
        API services to see how everything fits together.
      </p>
      <div className="flex items-center gap-3">
        <Button variant="primary" onClick={() => window.open('https://turbo.build/repo', '_blank')}>
          Read Turborepo Docs
        </Button>
        <Button variant="secondary" onClick={() => window.open('https://pnpm.io/', '_blank')}>
          Learn pnpm
        </Button>
      </div>
      <Link className="text-sm text-blue-600 underline" href="/api/hello">
        Visit API example
      </Link>
    </main>
  );
}
