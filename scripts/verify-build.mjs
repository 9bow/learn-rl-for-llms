import assert from 'node:assert/strict';
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { parse } from 'parse5';
import { createFlowchartRenderer } from '../src/components/learning/flowchart.mjs';

// Vite checks the uncompressed size of each minified JavaScript chunk.
const assets = 'dist/_astro';
const chunks = readdirSync(assets, { recursive: true }).filter(file => file.endsWith('.js'));
assert(chunks.length, 'No client chunks found');
for (const file of chunks) {
  const bytes = statSync(join(assets, file)).size;
  assert(bytes <= 500_000, `${file} exceeds 500 kB (${bytes} bytes)`);
}

// Check the actual props shipped to the browser, after MDX and HTML escaping.
function* charts(node) {
  if (node.tagName === 'astro-island') {
    const attrs = Object.fromEntries(node.attrs.map(({ name, value }) => [name, value]));
    if (attrs['component-url']?.includes('/Mermaid.')) {
      // Astro serializes string props as [type tag, value].
      yield JSON.parse(attrs.props).chart[1];
    }
  }
  for (const child of node.childNodes ?? []) yield* charts(child);
}

const renderer = await createFlowchartRenderer();
let count = 0;
for (const file of readdirSync('dist', { recursive: true })) {
  if (!file.endsWith('.html')) continue;
  const html = readFileSync(join('dist', file), 'utf8');
  if (!html.includes('/Mermaid.')) continue;
  for (const source of charts(parse(html))) {
    try {
      const { svg, width, height } = await renderer.render(`chart-${++count}`, source.trim());
      assert(svg.includes('<svg') && width > 0 && height > 0, 'Empty diagram');
    } catch (cause) {
      throw new Error(`Cannot render Mermaid diagram in ${file}`, { cause });
    }
  }
}
assert(count, 'No Mermaid diagrams found');
console.log(`Verified ${chunks.length} JS chunks and ${count} Mermaid diagrams.`);
