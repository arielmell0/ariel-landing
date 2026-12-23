const rawBase = import.meta.env.BASE_URL || '/';
export const base = rawBase === '/' ? '' : rawBase.replace(/\/$/, '');

/** Prefix an app-relative path with Astro's configured base URL. */
export function withBase(path: string): string {
  if (!path) return base || '/';
  const normalized = path.startsWith('/') ? path : `/${path}`;
  return `${base}${normalized}`;
}
