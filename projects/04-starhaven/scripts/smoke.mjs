// Browser smoke test: serves the project statically, opens it in headless Chromium (Playwright),
// and checks that the page loads without console errors and the a11y wiring is present.
// Usage: node scripts/smoke.mjs   (needs `playwright` installed; exits 0 with a SKIP note if not)
import http from 'node:http';
import { readFile } from 'node:fs/promises';
import { extname, join, normalize } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('..', import.meta.url));
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json' };

const server = http.createServer(async (req, res) => {
  const path = normalize(decodeURIComponent(new URL(req.url, 'http://x').pathname)).replace(/^(\.\.[/\\])+/, '');
  try {
    const data = await readFile(join(root, path === '/' ? 'index.html' : path));
    res.writeHead(200, { 'content-type': TYPES[extname(path)] ?? 'text/plain' }); res.end(data);
  } catch { res.writeHead(404); res.end('nf'); }
});
await new Promise((r) => server.listen(0, r));
const url = `http://localhost:${server.address().port}/?seed=smoke`;

let pw;
try { pw = await import('playwright'); } catch { console.log('SKIP: playwright not installed'); server.close(); process.exit(0); }

const browser = await pw.chromium.launch();
const page = await browser.newPage();
const errors = [];
page.on('pageerror', (e) => errors.push(e.message));
page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
const checks = [];
const check = (name, ok) => { checks.push([name, ok]); console.log(`${ok ? 'PASS' : 'FAIL'} ${name}`); };

await page.goto(url);
await page.waitForSelector('#map');
check('canvas is keyboard focusable', await page.$eval('#map', (c) => c.tabIndex === 0));
check('skip link present', !!(await page.$('a.skip-link')));
check('live region present', !!(await page.$('#announcer[aria-live=polite]')));
await page.focus('#map');
await page.keyboard.press('ArrowRight');
const said = await page.$eval('#announcer', (e) => e.textContent);
check('arrow key announces a system', said.length > 0);
check('every button has a name', await page.$$eval('button', (bs) => bs.every((b) => (b.getAttribute('aria-label') || b.textContent || '').trim().length > 0)));
check('no console errors', errors.length === 0);
if (errors.length) console.log(errors.join('\n'));
await browser.close(); server.close();
process.exit(checks.every(([, ok]) => ok) ? 0 : 1);
