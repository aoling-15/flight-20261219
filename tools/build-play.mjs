// Build play.html: one self-contained file, zero external references.
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, '..');
const index = readFileSync(join(root, 'game', 'index.html'), 'utf8');
const css = readFileSync(join(root, 'game', 'styles.css'), 'utf8');
const scripts = [...index.matchAll(/<script src="(src\/[^"]+)"><\/script>/g)].map((m) => m[1]);
if (scripts.length < 80) throw new Error(`expected 80+ modules, found ${scripts.length}`);
let html = index.replace('<link rel="stylesheet" href="styles.css">', `<style>\n${css}\n</style>`);
for (const src of scripts) {
  const code = readFileSync(join(root, 'game', src), 'utf8');
  if (code.includes('</script>')) throw new Error(`${src} contains a closing script tag`);
  html = html.replace(`<script src="${src}"></script>`, `<script>\n// ---- ${src} ----\n${code}\n</script>`);
}
if (/(src|href)="https?:/.test(html) || /url\(https?:/.test(html)) throw new Error('external reference leaked');
writeFileSync(join(root, 'play.html'), html);
console.log(`play.html built: ${scripts.length} modules inlined, ${html.length} bytes, zero external refs`);
