// HTML paginável → PDF de impressão via Paged.js + Chrome do sistema (puppeteer-core). Uso: node tools/print-pdf.mjs in.html out.pdf
import puppeteer from "puppeteer-core"; import { readFileSync } from "node:fs"; import { resolve, dirname } from "node:path"; import { fileURLToPath, pathToFileURL } from "node:url";
const [,, input, output] = process.argv; const here = dirname(fileURLToPath(import.meta.url));
const chrome = process.env.CHROME_PATH || "/usr/bin/google-chrome";
const paged = readFileSync(resolve(here, "node_modules/pagedjs/dist/paged.polyfill.js"), "utf8");
const browser = await puppeteer.launch({ executablePath: chrome, headless: true, args: ["--no-sandbox", "--disable-gpu", "--allow-file-access-from-files"] });
const page = await browser.newPage();
await page.goto(pathToFileURL(resolve(input)).href, { waitUntil: "networkidle0" });
await page.evaluate(() => { window.PagedConfig = { auto: false }; });
await page.addScriptTag({ content: paged });
await page.evaluate(async () => { await window.PagedPolyfill.preview(); });
// Bloco que parte logo na abertura deixa uma moldura vazia no pé da página (p. 123 do build de 05/12/2026):
// o primeiro pedaço não tem texto nem imagem. Esconde só esse pedaço; o bloco inteiro segue na página seguinte.
const vazios = await page.evaluate(() => { let n = 0; for (const e of document.querySelectorAll("[data-split-to]")) {
  if (!e.textContent.trim() && !e.querySelector("img,svg")) { e.style.display = "none"; n++; } } return n; });
if (vazios) console.log(`pdf: ${vazios} moldura(s) vazia(s) de bloco partido escondida(s)`);
await page.pdf({ path: resolve(output), preferCSSPageSize: true, printBackground: true, displayHeaderFooter: false });
await browser.close(); console.log("pdf:", output);
