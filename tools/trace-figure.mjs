// Vetoriza uma ilustração de tinta (bitmap) em SVG P&B e renderiza um PNG de 1650 px para o EPUB.
// uso: node tools/trace-figure.mjs <entrada.jpg|png> <saida-sem-extensao> [threshold=170] [crop=WxH+X+Y]
import { createRequire } from 'node:module'; import { execFileSync } from 'node:child_process';
import { writeFileSync, readFileSync, mkdtempSync } from 'node:fs'; import { tmpdir } from 'node:os'; import { join } from 'node:path';
const require = createRequire(import.meta.url); const potrace = require('potrace'); const puppeteer = require('puppeteer-core');
const [,, input, out, thr = '170', crop] = process.argv;
const tmp = mkdtempSync(join(tmpdir(), 'trace-')); const bw = join(tmp, 'bw.png');
// limpeza: cinza → limiar → preto/branco puro (remove textura de papel e sépia)
execFileSync('convert', [input, ...(crop ? ['-crop', crop, '+repage'] : []), '-colorspace', 'Gray', '-threshold', `${Math.round(thr / 2.55)}%`, bw]);
const svg = await new Promise((res, rej) => potrace.trace(bw, { threshold: 128, turdSize: +(process.env.TURD || 3), optTolerance: 0.3, color: '#000', background: '#fff' }, (e, s) => e ? rej(e) : res(s)));
writeFileSync(`${out}.svg`, svg);
const w = +svg.match(/width="(\d+)/)[1], h = +svg.match(/height="(\d+)/)[1];
const browser = await puppeteer.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--headless=new', '--no-sandbox'] });
const page = await browser.newPage(); const W = 1650, H = Math.round(h * W / w);
await page.setViewport({ width: W, height: H, deviceScaleFactor: 1 });
await page.setContent(`<body style="margin:0;background:#fff"><img src="data:image/svg+xml;base64,${Buffer.from(svg).toString('base64')}" style="width:${W}px;height:${H}px;display:block"></body>`);
await page.evaluate(() => Promise.all([...document.images].map(i => i.decode())));
await page.screenshot({ path: `${out}.png`, clip: { x: 0, y: 0, width: W, height: H } }); await browser.close();
console.log(`${out}.svg (${w}x${h} → vetor) | ${out}.png ${W}x${H}px | ${(readFileSync(`${out}.svg`).length/1024).toFixed(0)} KB svg`);
