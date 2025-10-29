import './globals.css';
import type { ReactNode } from 'react';

export const metadata = {
  title: 'Acme Platform',
  description: 'Acme Turborepo starter built with Next.js 14',
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
