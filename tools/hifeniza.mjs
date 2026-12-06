// Hifenização pt-BR para o PDF de impressão. O Chrome headless não hifeniza português, e justificar sem hifenizar
// abre buracos entre as palavras; por isso o build marca os pontos de quebra (hífen condicional, U+00AD) antes de
// paginar. Só o impresso passa por aqui: o leitor de e-book justifica por conta própria.
// Regras: palavra de 7 letras ou mais, toda em minúsculas, com 3 letras ou mais de cada lado da quebra; nada em
// palavra colada a dígito, ponto, barra, hífen, arroba ou sublinhado (código, caminho, URL, palavra composta).
// Exceções ao dicionário: tools/hifenizacao-excecoes.txt (uma palavra por linha, já separada por hífen).
// Uso: import { hifeniza } · teste: node tools/hifeniza.mjs --selftest
import { createRequire } from "node:module"; import { readFileSync, existsSync } from "node:fs";
import { dirname, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const here = dirname(fileURLToPath(import.meta.url)); const require = createRequire(import.meta.url);
const SHY = "­", MIN = 7, LADO = 3;
let silabas = null;
function carrega() {
  if (silabas) return;
  const { hyphenateSync } = require("hyphen/pt");
  const exc = new Map(); const arq = resolve(here, "hifenizacao-excecoes.txt");
  if (existsSync(arq)) for (const l of readFileSync(arq, "utf8").split("\n")) {
    const w = l.replace(/#.*/, "").trim(); if (w) exc.set(w.replaceAll("-", ""), w.split("-"));
  }
  silabas = w => exc.get(w) || hyphenateSync(w, { hyphenChar: SHY, minWordLength: MIN }).split(SHY);
}
export function palavra(w) {
  carrega(); const s = silabas(w); let out = "", feito = 0;
  for (let i = 0; i < s.length; i++) {
    if (i > 0 && feito >= LADO && w.length - feito >= LADO) out += SHY;
    out += s[i]; feito += s[i].length;
  }
  return out;
}
const RX = /(^|[^\p{L}\p{N}._\/@\-–])([\p{Ll}]{7,})(?![\p{L}\p{N}_\/@\-–’']|\.[\p{L}\p{N}])/gu;
export function hifeniza(texto) { return texto.replace(RX, (m, antes, w) => antes + palavra(w)); }

if (process.argv.includes("--selftest")) {
  const v = s => s.replaceAll(SHY, "-"); let falhas = 0;
  const casos = [   // [entrada, saída esperada com "-" no lugar do hífen condicional]
    ["responsabilidade", "res-pon-sa-bi-li-dade"], ["configuração", "con-fi-gu-ra-ção"], ["repositório", "repo-si-tó-rio"],
    ["perspectiva", "pers-pec-tiva"], ["sublinhar", "sub-li-nhar"], ["subordinado", "sub-or-di-nado"],
    ["exceção", "exce-ção"], ["arquivo", "arquivo"], ["sessão", "sessão"], ["guerra", "guerra"],
    ["O desenvolvedor", "O desen-vol-ve-dor"], ["Organização", "Organização"],
    ["docs/regras/enriquecimento.md", "docs/regras/enriquecimento.md"], ["check-evidence", "check-evidence"],
    ["settings.json", "settings.json"], ["verificação.", "veri-fi-ca-ção."], ["(compartilhada)", "(com-par-ti-lhada)"],
  ];
  for (const [e, s] of casos) { const g = v(hifeniza(e)); if (g !== s) { falhas++; console.log(`hifeniza: "${e}" → "${g}", esperado "${s}"`); } }
  // mutante: sem a regra dos três caracteres de cada lado, "exceção" quebraria em "ex-"
  if (!v(require("hyphen/pt").hyphenateSync("exceção", { hyphenChar: SHY })).startsWith("ex-")) { falhas++; console.log("hifeniza: o mutante não morde (o dicionário mudou?)"); }
  console.log(`hifeniza --selftest: ${casos.length} caso(s) e 1 mutante, ${falhas} falha(s)`); process.exit(falhas ? 1 : 0);
}
