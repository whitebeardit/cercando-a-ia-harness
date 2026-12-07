# Roteiro de narração (audiolivro do livro completo)

Decisão do fundador em 06/12/2026: o livro completo sai em áudio antes do KDP, com o capítulo 04 de prova.

- O texto do livro não muda por causa do áudio. O roteiro é gerado: `make audio N=04` lê o capítulo resolvido e
  `audio/04.yaml` e grava `build/audio/04-*.txt`.
- Painel e tabela não são lidos: cada um tem uma `fala` em `audio/NN.yaml`, na ordem do capítulo. A fala diz o que o
  painel mostra e por que importa; não narra sintaxe e não traz fato que o capítulo não tenha.
- Trecho que não se lê em voz alta (caminho, comando, flag, "abaixo", "acima") ganha uma troca em `trocas`. Termo que
  se repete no livro vai para `audio/pronuncia.yaml`.
- Regras de ouvido (crítica de ouvinte independente, 06/12/2026), todas cobradas pelo script:
  parêntese vira aposto ou frase própria; citação literal longa vira discurso indireto; versão de três partes sai
  ("uma versão recente, cujo número está no livro"); "seção N" vira nome (`secoes`); "tabela", "coluna", "painel" e
  "da esquerda para a direita" não se falam; catraca, passo e item levam ordinal ou nome, e o numeral fica para o
  código de saída. Caixa ganha frase de fecho ("Fim do caso real."), e checklist vira "Item um…" com "Fim do
  checklist.".
- A fala não repete a enumeração que o parágrafo vizinho já fez, e a frase de chamada que anunciava o painel
  ("O kit:") sai quando a fala já o anuncia. Parágrafo que só fala de página impressa é refeito em `paragrafos`.
- Relato em primeira pessoa do autor não se mexe além do que não se lê em voz alta.
- O script reprova se faltar fala, se uma `chave` ou um `de` não casar exatamente uma vez, ou se sobrar trecho que
  não se lê. Capítulo que muda depois do roteiro pronto faz o roteiro reprovar.
- Limites conhecidos do script (contornados por troca nos capítulos): painel, lista ou figura DENTRO de caixa não são
  reconhecidos; linha de prosa que começa por número e ponto parte o parágrafo; toda lista numerada vira "Passo N";
  `aceitos` vale para o capítulo inteiro; a troca também casa dentro de uma fala.
- Fala e troca são texto na voz do fundador escrito pelo editor: proposta até ele ler ou ouvir, com registro em
  `docs/autorizacoes/entrevista-voz.md`.
- **Apêndices não entram no áudio** (decisão dele, 06/12/2026): ficam no PDF de apoio do ouvinte. O roteiro cobre o
  prefácio, os capítulos 01 a 16 e o fecho.
- **Onde o roteiro serve** (levantado em 06/12/2026 nas páginas de ajuda das lojas; reler antes de subir): só em loja
  que recebe o arquivo de áudio pronto. Google Play Livros (campo "voz sintetizada" no envio), Kobo (narrador
  declarado como voz sintetizada) e Spotify (opção de narração digital; Brasil não confirmado) aceitam voz
  sintetizada. A Audible exige narração humana. Narração automática do Google Play e voz virtual do KDP partem do
  e-book e leriam código e tabela: não servem.
- **Prova em voz**: recomendação dada a ele, Google Cloud Text-to-Speech com vozes Chirp 3 HD (pt-BR na lista; 1
  milhão de caracteres grátis por mês na tabela oficial de preços; o livro tem cerca de 430 mil). Falta ele criar o
  projeto, passar a chave e autorizar o envio do texto.
- **Áudio gerado (06/12/2026)**: Gemini 3.8 Flash TTS, voz "Koda", escolhida por ele depois de ouvir duas. O cap. 04
  saiu pela tela do AI Studio no uso grátis (o Google declara usar esse conteúdo para melhorar os produtos; ele
  aceitou para a prova) e foi aprovado por ele. Os outros 17 arquivos saíram pela API com chave paga, em que o Google
  declara não usar o conteúdo. São 18 arquivos e 7h06. Cada roteiro é partido em partes de cerca de 1.100 palavras,
  porque o limite de saída do modelo dá uns 11 minutos por pedido. Os arquivos ficam fora do repositório.
- Em aberto, decisão dele: quem narra e em que loja sai. Ele quer ouvir uma prova em voz sintetizada e disse que
  indica o serviço depois (06/12/2026). Mandar o texto
  a um serviço de voz de fora é publicar o texto fora: só com o sim dele.
