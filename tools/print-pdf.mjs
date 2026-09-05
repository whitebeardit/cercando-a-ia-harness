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
await page.pdf({ path: resolve(output), preferCSSPageSize: true, printBackground: true, displayHeaderFooter: false });
await browser.close(); console.log("pdf:", output);
