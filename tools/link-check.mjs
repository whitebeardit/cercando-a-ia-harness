import { readdirSync, readFileSync, existsSync } from "node:fs"; import { join, dirname, resolve } from "node:path";
const dir = process.argv[2] || "build/md"; let errs = 0;
for (const f of readdirSync(dir).filter(x => x.endsWith(".md"))) {
  const t = readFileSync(join(dir, f), "utf8").replace(/```[\s\S]*?```/g, "");  // ignora blocos cercados (trechos injetados)
  for (const m of t.matchAll(/\]\(([^)#\s]+)(#[^)]*)?\)/g)) { const l = m[1]; if (/^(https?:|mailto:)/.test(l)) continue;
    const p = l.startsWith("/") ? l : resolve(dirname(join(dir, f)), l); if (!existsSync(p) && !existsSync(resolve(l))) { console.log(`${f}: link quebrado: ${l}`); errs++; } }
}
console.log(`link-check: ${errs} erro(s)`); process.exit(errs ? 1 : 0);
