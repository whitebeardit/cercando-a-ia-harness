// Demonstração para o cap. 06: sobe o laboratório (enrichment-lab, já compilado em dist/) numa porta livre do
// localhost, envia um evento com um campo a mais e imprime a resposta. Tudo em processo; nada sai desta máquina.
// uso: node tools/lab-contrato-400.cjs   (rodado por tools/capture-tree.sh dentro do archive do kit em kit.ref)
const path = require('node:path');
const lab = process.cwd();
const { criarServicos } = require(path.join(lab, 'dist/src/infrastructure/config/factories.js'));
const { criarApp } = require(path.join(lab, 'dist/src/interfaces/http/server.js'));
const s = criarServicos({ LOG_NIVEL: 'error' }, () => {});
const srv = criarApp(s).listen(0, async () => {
  const evento = {
    schemaVersion: '2.1', type: 'CLIENTE.NOVO', origin: 'cliente:app',
    eventId: '7d2f1e1c-2b7c-4b1e-9d5c-0a1b2c3d4e5f', updatedAt: '2026-08-30T12:00:00Z',
    documento: '12345678900', tipoPessoa: 'F',  // reprova na validação de propósito (AD-036)
    data: { cadastro: { nome: 'Ana Exemplo' } },
    campoNovo: 'que o front precisava',
  };
  const r = await fetch(`http://localhost:${srv.address().port}/v1/eventos`, {
    method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(evento),
  });
  console.log(`HTTP ${r.status}`);
  console.log(JSON.stringify(await r.json(), null, 2));
  srv.close();
});
