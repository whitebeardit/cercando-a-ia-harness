// Diagramas do livro: assets/figuras/<nome>.fig.html (miolo em HTML) + styles/figuras.css → <nome>.svg e <nome>.png.
// O SVG sai do PDF do Chrome por pdftocairo, com o texto em curvas: não depende de fonte instalada em quem lê.
// Uso: node tools/build-figures.mjs [nome ...]   (sem nome: todos)   ·   precisa de pdftocairo (poppler-utils)
import puppeteer from "puppeteer-core";
import { readFileSync, writeFileSync, readdirSync, mkdtempSync, rmSync } from "node:fs";
import { resolve, dirname, join } from "node:path"; import { fileURLToPath, pathToFileURL } from "node:url";
import { execFileSync } from "node:child_process"; import { tmpdir } from "node:os";
const here = dirname(fileURLToPath(import.meta.url)); const root = resolve(here, "..");
const dir = resolve(root, "assets/figuras"); const css = pathToFileURL(resolve(root, "styles/figuras.css")).href;
const want = process.argv.slice(2);
const names = readdirSync(dir).filter(f => f.endsWith(".fig.html")).map(f => f.replace(/\.fig\.html$/, ""))
  .filter(n => !want.length || want.includes(n)).sort();
if (!names.length) { console.error("build-figures: nenhuma figura"); process.exit(1); }
const tmp = mkdtempSync(join(tmpdir(), "figs-"));
const launch = () => puppeteer.launch({ executablePath: process.env.CHROME_PATH || "/usr/bin/google-chrome", headless: true,
  args: ["--no-sandbox", "--disable-gpu", "--allow-file-access-from-files"] });
async function build(n) {
  const body = readFileSync(join(dir, n + ".fig.html"), "utf8");
  const html = join(tmp, n + ".html");
  writeFileSync(html, `<!doctype html><html lang="pt-BR"><meta charset="utf-8"><link rel="stylesheet" href="${css}">` +
    `<body><div class="fig">${body}</div></body></html>`);
  const browser = await launch();
  try {
    const page = await browser.newPage();
    await page.setViewport({ width: 760, height: 900, deviceScaleFactor: 3 });
    await page.goto(pathToFileURL(html).href, { waitUntil: "networkidle0" });
    await page.evaluate(() => document.fonts.ready);
    const fig = await page.$(".fig"); const box = await fig.boundingBox();
    const over = await page.evaluate(() => [...document.querySelectorAll(".fig *")]
      .filter(e => e.clientWidth > 0 && e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== "inline")
      .map(e => e.textContent.trim().slice(0, 40)));
    if (over.length) console.warn(`build-figures: aviso — ${n}: texto maior que a caixa em: ${over.join(" | ")}`);
    await fig.screenshot({ path: join(dir, n + ".png") });
    const w = Math.ceil(box.width), h = Math.ceil(box.height);
    await page.addStyleTag({ content: `@page{size:${w}px ${h}px;margin:0}` });
    const pdf = join(tmp, n + ".pdf");
    await page.pdf({ path: pdf, width: w + "px", height: h + "px", printBackground: true, pageRanges: "1" });
    execFileSync("pdftocairo", ["-svg", pdf, join(dir, n + ".svg")]);
    console.log(`figura: ${n}  ${w}×${h}`);
  } finally { await browser.close().catch(() => {}); }
}
try {
  for (const n of names) {
    // o Chrome do sistema às vezes cai ao abrir ("Navigating frame was detached", "Connection closed"): um navegador
    // por figura e até quatro tentativas (forma.md, 04/12/2026)
    for (let i = 0; ; i++) { try { await build(n); break; } catch (e) { if (i >= 3) throw e; } }
  }
} finally { rmSync(tmp, { recursive: true, force: true }); }
