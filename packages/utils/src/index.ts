export function sleep(ms: number): Promise<void> {
  return new Promise(resolve => {
    setTimeout(resolve, ms);
  });
}

export function assert(condition: unknown, message: string): asserts condition {
  if (!condition) {
    throw new Error(message);
  }
}

export function createLogger(scope: string) {
  return {
    info: (message: string, ...args: unknown[]) =>
      console.log(`[${scope}]`, message, ...args),
    warn: (message: string, ...args: unknown[]) =>
      console.warn(`[${scope}]`, message, ...args),
    error: (message: string, ...args: unknown[]) =>
      console.error(`[${scope}]`, message, ...args),
  } as const;
}
