// Demonstração para o cap. 12: sobe o laboratório (enrichment-lab, compilado em dist/) numa porta livre do
// localhost, envia um evento com um `x-cid` conhecido e um documento inválido, roda o worker e procura o `cid`
// nas linhas de log — o `trace-finder` em miniatura. Tudo em processo; nada sai desta máquina.
// uso: node tools/lab-trace-finder.cjs   (rodado por tools/capture-tree.sh dentro do archive do kit em kit.ref)
const path = require('node:path');
const lab = process.cwd();
const { criarServicos } = require(path.join(lab, 'dist/src/infrastructure/config/factories.js'));
const { criarApp } = require(path.join(lab, 'dist/src/interfaces/http/server.js'));

const CID = 'c-7a1f3e';
const linhas = [];
const s = criarServicos({ LOG_NIVEL: 'info' }, (l) => linhas.push(l));
const srv = criarApp(s).listen(0, async () => {
  const evento = {
    schemaVersion: '2.1', type: 'CLIENTE.ATUALIZADO', origin: 'cliente:app',
    eventId: '6f1c2a9e-8b3d-4c1e-9a7f-2d5b8e4c1a30', updatedAt: '2026-08-30T13:02:11Z',
    documento: '12345678900', tipoPessoa: 'F',
    data: { cadastro: { nome: 'Ana Exemplo' } },
  };
  const r = await fetch(`http://localhost:${srv.address().port}/v1/eventos`, {
    method: 'POST',
    headers: { 'content-type': 'application/json', 'x-cid': CID },
    body: JSON.stringify(evento),
  });
  console.log(`HTTP ${r.status} ${JSON.stringify(await r.json())}`);
  const resultado = await s.worker.processarPendentes();
  console.log(`worker: ${JSON.stringify(resultado)}`);
  const achadas = linhas.map((l) => JSON.parse(l)).filter((l) => l.cid === CID);
  console.log(`\n$ busca por cid=${CID}   # ${achadas.length} linha(s)`);
  for (const l of achadas) {
    for (const campo of ['nivel', 'msg', 'ruleId', 'motivo', 'eventId', 'cid', 'trace_id', 'documento']) {
      if (l[campo] !== undefined) console.log(`  ${campo.padEnd(9)} ${l[campo]}`);
    }
  }
  srv.close();
});
