import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
export const collections = { capitulos: defineCollection({ loader: glob({ pattern: '*.mdx', base: './src/content/capitulos' }) }) };
