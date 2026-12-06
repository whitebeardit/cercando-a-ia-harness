// HTML paginável → PDF de impressão via Paged.js + Chrome do sistema (puppeteer-core). Uso: node tools/print-pdf.mjs in.html out.pdf
import puppeteer from "puppeteer-core"; import { hifeniza } from "./hifeniza.mjs"; import { readFileSync } from "node:fs"; import { resolve, dirname } from "node:path"; import { fileURLToPath, pathToFileURL } from "node:url";
const [,, input, output] = process.argv; const here = dirname(fileURLToPath(import.meta.url));
const chrome = process.env.CHROME_PATH || "/usr/bin/google-chrome";
const paged = readFileSync(resolve(here, "node_modules/pagedjs/dist/paged.polyfill.js"), "utf8");
const browser = await puppeteer.launch({ executablePath: chrome, headless: true, args: ["--no-sandbox", "--disable-gpu", "--allow-file-access-from-files"] });
const page = await browser.newPage();
await page.goto(pathToFileURL(resolve(input)).href, { waitUntil: "networkidle0" });
// Título de seção não fica sozinho com uma linha no pé da página (pedido do fundador, 06/12/2026, pp. 23 e 24):
// o título anda junto com os parágrafos curtos que vêm logo depois, até somarem umas três linhas. Se antes disso
// vier parágrafo comprido, caixa, tabela, figura ou código, o grupo pede para não se separar do bloco seguinte.
const juntos = await page.evaluate(() => { let n = 0; const LINHAS3 = 260;
  for (const h of document.querySelectorAll("h2,h3")) {
    if (h.closest("nav,.documento,.junto")) continue;
    const grupo = [h]; let letras = 0, segue = false;
    for (let e = h.nextElementSibling; e && letras < LINHAS3 && grupo.length < 4; e = e.nextElementSibling) {
      // parágrafo comprido não entra no grupo (viraria um bloco grande que não parte): ele só não pode se separar
      if (e.tagName !== "P" || e.textContent.length >= LINHAS3) { segue = true; break; }
      grupo.push(e); letras += e.textContent.length;
    }
    if (grupo.length < 2) continue;   // título sozinho já tem break-after:avoid no print.css
    const d = document.createElement("div"); d.className = segue ? "junto segue" : "junto";
    h.parentNode.insertBefore(d, h); for (const g of grupo) d.appendChild(g); n++;
  }
  return n; });
console.log(`pdf: ${juntos} título(s) de seção presos ao texto seguinte`);
// Texto justificado pede hifenização, e o Chrome headless não hifeniza português: os pontos de quebra entram aqui,
// antes de paginar, só na prosa (parágrafo e item de lista fora de código, tabela, painel, legenda e título).
const FORA = "pre,code,kbd,table,figure,figcaption,h1,h2,h3,h4,h5,h6,nav,.documento,.codigo,.terminal,.arquivo,.epigrafe,script,style";
const textos = await page.evaluate((fora) => { window.__nos = []; const out = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let n = w.nextNode(); n; n = w.nextNode()) { const p = n.parentElement;
    if (!p || p.closest(fora) || !p.closest("p,li,dd") || n.nodeValue.trim().length < 7) continue;
    window.__nos.push(n); out.push(n.nodeValue); }
  return out; }, FORA);
const hif = textos.map(hifeniza);
await page.evaluate((novos) => { window.__nos.forEach((n, i) => { n.nodeValue = novos[i]; }); delete window.__nos; }, hif);
console.log(`pdf: ${hif.filter((t, i) => t !== textos[i]).length} trecho(s) de prosa hifenizado(s)`);
await page.evaluate(() => { window.PagedConfig = { auto: false }; });
await page.addScriptTag({ content: paged });
await page.evaluate(async () => { await window.PagedPolyfill.preview(); });
// Depois de paginar, o hífen condicional que não foi usado sai do texto e o que caiu em fim de linha vira hífen
// de verdade: sem isso a camada de texto do PDF fica com U+00AD no meio das palavras e a busca não as acha.
const quebras = await page.evaluate(() => { let usados = 0; const r = document.createRange();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); const nos = [];
  for (let n = w.nextNode(); n; n = w.nextNode()) if (n.nodeValue.includes("\u00AD")) nos.push(n);
  for (const n of nos) { const s = n.nodeValue; let out = "";
    for (let i = 0; i < s.length; i++) {
      if (s[i] !== "\u00AD") { out += s[i]; continue; }
      if (i === 0 || i + 1 >= s.length) continue;
      r.setStart(n, i - 1); r.setEnd(n, i); const a = r.getBoundingClientRect();
      r.setStart(n, i + 1); r.setEnd(n, i + 2); const b = r.getBoundingClientRect();
      if (b.top > a.top + a.height / 2 || b.left < a.left) { out += "-"; usados++; }
    }
    n.nodeValue = out; }
  return usados; });
console.log(`pdf: ${quebras} palavra(s) partida(s) em fim de linha`);
// Bloco que parte logo na abertura deixa uma moldura vazia no pé da página (p. 123 do build de 05/12/2026):
// o primeiro pedaço não tem texto nem imagem. Esconde só esse pedaço; o bloco inteiro segue na página seguinte.
const vazios = await page.evaluate(() => { let n = 0; for (const e of document.querySelectorAll("[data-split-to]")) {
  if (!e.textContent.trim() && !e.querySelector("img,svg")) { e.style.display = "none"; n++; } } return n; });
if (vazios) console.log(`pdf: ${vazios} moldura(s) vazia(s) de bloco partido escondida(s)`);
await page.pdf({ path: resolve(output), preferCSSPageSize: true, printBackground: true, displayHeaderFooter: false });
await browser.close(); console.log("pdf:", output);
