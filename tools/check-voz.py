#!/usr/bin/env python3
"""check-voz.py — marcas de texto de máquina na prosa (guia de estilo › Marcas de texto de máquina; AD-055, 19/09/2026).

O livro foi escrito por agentes, e a prosa de agente tem sintaxe reconhecível: travessão em uma frase a cada três,
antítese corretiva ("não é X, é Y") em quase todo parágrafo, anúncio numerado ("três propriedades…"), parágrafo que
fecha em aforismo e molde repetido de capítulo em capítulo. Este gate mede essas marcas na prosa (mesma extração de
`check-apendice.py`, em `tools/prosa.py`), com frase cortada em `.`, `!` e `?` — aqui o `:` NÃO corta, porque o
dois-pontos de revelação é uma das marcas.

Fora da MEDIDA DE GATE: as caixas `.caso-real` (fato, fonte, número e atributo não mudam por voz), as epígrafes e as
frases aprovadas verbatim pelo fundador, listadas em `docs/autorizacoes/verbatim-fundador.txt` (a abertura in medias
res, a punchline, a frase-regra do livro, o fecho da abertura) — material dele não se "corrige". O arquivo é privado;
sem ele (harness público) nada é isentado. Nos apêndices
(`book/9*.md`) valem só as regras 1, 2, 4 e 14 — frase e remissão de apêndice são de `check-apendice.py`.

Regras por arquivo (exit 1 se um arquivo REVISADO falhar):
  1. travessões ≤ MAX_TRAVESSAO_POR_MIL por mil palavras (o travessão de verbete `**termo** — …` é estrutura, não conta);
  2. no máximo um par de travessões (dois "—") por frase;
  3. `—` + `:` + `;` somados ≤ MAX_PONTUACAO_POR_MIL — sem isto o travessão só migra para o dois-pontos;
  4. antítese corretiva ≤ MAX_ANTITESE_POR_MIL ("X, não Y" · "Não é X…" · "não é X. É Y" · "o problema não é…" ·
     "deixa de ser X e passa a ser Y");
  5. anúncio numerado ≤ MAX_ANUNCIO_POR_MIL ("duas coisas", "três propriedades", "Primeira: …");
  6. fechos curtos ≤ MAX_FECHOS_CURTOS por arquivo: parágrafo de ≥ 3 frases cuja última tem ≤ 9 palavras (a
     frase-regra inteira em negrito e a frase que termina em `:` — chamada de painel — não contam);
  7. frases acima de 40 palavras ≤ MAX_PCT_FRASE_LONGA % do arquivo. O teto começou em 3 % e achatou o piloto: o
     cap. 10 chegou a 0 % com 89 das 127 frases entre 10 e 24 palavras. Frase longa não é a marca — a marca era a
     frase longa costurada com travessão; os capítulos de 19/09/2026 iam de 5 % a 17 %;
  8. PISO: coeficiente de variação do tamanho de frase (desvio-padrão ÷ média) ≥ MIN_CV_FRASE. Gate que só mede
     excesso produz aforismo — a AD-044 registra a variação caindo de 11,5 para 9,0 e o fundador reprovando o texto
     "sem ligação". O piso é relativo porque o desvio absoluto encolhe junto com a frase: no piloto do cap. 10 a
     média foi de 20,2 para 16,0 palavras e o desvio de 12,3 para 8,3, com o `book-reviewer` lendo "mais plano, não
     monótono". O valor vem do único texto deste livro que um humano julgou pelo fôlego: o apêndice E que o fundador
     reprovou na AD-044 mede 0,40 (`git show 9f0c6e7^:book/94-perfil-node-ts.md`) e a reescrita que ele aceitou, 0,46.
     O piso guarda contra o colapso; não afina ritmo — 0,50, o primeiro valor, caía em cima de prosa aceitável
     (cap. 14 em 0,48) e fazia o gate virar com uma vírgula. Terceira e última calibração (19/09): o erro fica em
     0,40, que é o texto reprovado, e entre 0,40 e 0,45 sai só um AVISO. Motivo: o número é dominado pelas frases
     de 40 a 57 palavras costuradas com travessão — tirá-las derruba o desvio mesmo quando a distribuição melhora. Na
     terceira passada do cap. 10 o `detector-de-voz` leu "distribuição mais variada que nas duas versões
     anteriores" (12 frases de até 8 palavras, 5 de 35 ou mais) com o número em 0,44. Métrica e leitor discordaram,
     e quem julga ritmo é o leitor;
  9. frases com ", e" ≤ MAX_PCT_VIRGULA_E % — o travessão que sai não pode voltar como vírgula + "e": na primeira
     passada do cap. 10 a coordenação subiu de 28 % para 34 % das frases, contra 8 %–25 % nos outros capítulos
     (achado do `book-reviewer`, 19/09/2026). Dois fatos pedem ponto; ", e" fica para consequência;
 10. dois-pontos de revelação ("Sobra uma regra: …", "O rigor tem motivo: …") em ≤ MAX_PCT_REVELACAO % das frases —
     frase com `: ` que não termina em `:` (chamada de painel ou de lista) nem abre citação entre aspas. Em
     19/09/2026 os capítulos iam de 24 % a 45 %: pesa tanto quanto o travessão, e a regra 3 sozinha não via;
 11. revelação em roupa nova — ", que é", ", a de que", ", o que" pendurando o veredito — ≤ MAX_APOSTO_POR_MIL por
     mil palavras (o detector achou dez no cap. 10 depois que os dois-pontos saíram);
 12. parágrafo aberto por rótulo em negrito ("**O checklist é do repositório.** …") ≤ MAX_ROTULOS por arquivo —
     rótulo de caixa ("**Honestidade.**", "**Caso real — …**") e item de lista não contam;
 13. staccato: pares de frases seguidas com até 8 palavras ≤ MAX_PARES_CURTOS — é a outra cadência de máquina, a
     que aparece quando se parte frase para tirar travessão;
 14. moldes: cada expressão de MOLDES no máximo `por_arquivo` vezes no arquivo e em no máximo `arquivos` arquivos
     revisados ("A cena é composta" abria 8 dos 15 capítulos em 19/09/2026).

Só no relatório, sem teto: séries ritmadas "A, B e C" por mil e frases que abrem com artigo — o regex não separa
o trio de efeito ("lê, procura, executa e aponta") da enumeração que é conteúdo, então quem julga é o
`detector-de-voz`. E script em zero NÃO é capítulo sem voz de máquina: no piloto o cap. 10 passou com zero erro,
`leitor-teste` 4/5 e PASS do revisor, e o fundador leu "parece não ter passado pela revisão de detecção"; o
detector, em contexto limpo, achou 104 sinais. As marcas saem e os moldes ficam.

O que NÃO se mede aqui, de novo, é a coesão (ver o cabeçalho de `check-apendice.py`): quem julga é a pergunta de
leitura corrida do `leitor-teste` (piso 4) e o `book-reviewer`. E nenhum número daqui autoriza trocar um tique por
outro: `—` → `:` e "não é X, é Y" → "em vez de X, Y" são a mesma marca (o gate D do revisor confere).

Catraca por capítulo: só os arquivos listados em `docs/voz-revisados.txt` são barrados; os demais só aparecem no
relatório. Os tetos abaixo foram **calibrados no piloto que o fundador aprovou em 19/09/2026** (caps. 00 e 10):
cada um fica com folga sobre a medida do texto aprovado, e nenhum foi afrouxado para deixar o piloto passar — os
três que mudaram nesta calibração (travessão, soma de pontuação, aposto) foram **apertados**.

Uso: python3 tools/check-voz.py book/*.md                        (gate com catraca)
     python3 tools/check-voz.py --report book/*.md               (medidas de todos + moldes descobertos; exit 0)
     python3 tools/check-voz.py --achados book/10-*.md           (arquivo:linha · marca · trecho; exit 0)
     python3 tools/check-voz.py --invariantes HEAD book/10-*.md  (citações, números, diretivas, caixas e figuras
                                                                  iguais aos da ref — L-040: passada de forma é
                                                                  passada de conteúdo disfarçada)
     python3 tools/check-voz.py --selftest                       (mutantes do próprio gate; roda no harness-check)
"""
import collections, pathlib, re, statistics, subprocess, sys
from prosa import RE_CITACAO, RE_CODE, paragrafos, frases

MAX_TRAVESSAO_POR_MIL = 3.0   # calibrado no piloto aprovado (19/09): cap. 00 em 0,5 e cap. 10 em 0,4
MAX_TRAVESSOES_FRASE = 2
MAX_PONTUACAO_POR_MIL = 15.0  # idem: 6,7 e 8,8 no piloto aprovado
MAX_ANTITESE_POR_MIL = 1.0
MAX_ANUNCIO_POR_MIL = 1.0
MAX_FECHOS_CURTOS = 5      # era 3; parágrafo que termina no último fato costuma terminar curto ("Eu desanimei."), e é isso
                           # que o detector-de-voz recomenda — o script não separa fato seco de aforismo; o detector separa
MAX_PALAVRAS_FECHO = 9
MAX_PALAVRAS_FRASE = 40
MAX_PCT_FRASE_LONGA = 8.0
MIN_CV_FRASE = 0.40      # erro: tão plano quanto o apêndice que o fundador reprovou na AD-044
AVISO_CV_FRASE = 0.45    # aviso: abaixo da reescrita que ele aceitou; não barra
MAX_PCT_VIRGULA_E = 25.0
MAX_PCT_REVELACAO = 10.0
MAX_APOSTO_POR_MIL = 2.0      # idem: 1,0 e 0,8 no piloto aprovado
MAX_ROTULOS = 1
MAX_PARES_CURTOS = 3
# no-ai-slop (skill de Peter Yang, MIT, lida em 27/09/2026 pelo vault › dicas-de-ia/no-ai-slop): duas famílias
# que a régua daqui não media. Tetos no piloto aprovado — negrito decorativo 0,4/mil no cap. 00 e 0 no cap. 10;
# metadiscurso 0 nos dois.
MAX_NEGRITO_POR_MIL = 1.0
MAX_METADISCURSO_POR_MIL = 0.5
REVISADOS = pathlib.Path(__file__).resolve().parent.parent / "docs" / "voz-revisados.txt"
VERBATIM = pathlib.Path(__file__).resolve().parent.parent / "docs" / "autorizacoes" / "verbatim-fundador.txt"

_SER = r"(?:é|era|foi|são|eram)"
RE_ANTITESE = [re.compile(p, re.I) for p in (
    # cauda corretiva: "…, não Y" / "… — não Y" / "…; não Y", com Y nominal, preposicionado ou no infinitivo
    r"[,;—]\s+(?:e\s+)?não\s+(?:a|o|as|os|um|uma|de|do|da|dos|das|em|no|na|por|para|com|como|porque|que|mais|só|\w+[aei]r)\b",
    # "não é X; é Y" · "não é X. É Y" · "não é X — é Y"
    r"\bnão\s+" + _SER + r"\b[^.!?]{1,140}?[.;:—,]\s+" + _SER + r"\b",
    # "O problema não é…" · "A pergunta não é…"
    r"\b(?:problema|pergunta|ponto|questão|resposta|lição|diferença|erro|risco|objetivo)\b(?:\s+\w+){0,3}?\s+não\s+" + _SER + r"\b",
    # "deixa de ser X e passa a ser Y"
    r"\bdeix\w+\s+de\s+(?:ser|vir|depender)\b[^.!?]{1,160}?\bpass\w+\s+a\b",
)]
# frase que abre negando: "Não é…", "Não porque…", "Não se trata…"
RE_ABRE_NEGANDO = re.compile(r"^(?:[\"“(*_]*)Não\s+(?:" + _SER + r"|porque|para|por|se\s+trata|basta)\b")

_NUM = r"(?:duas|dois|três|quatro|cinco|seis|sete)"
_COISA = (r"(?:coisas|propriedades|frases|perguntas|razões|motivos|caminhos|fios|movimentos|lugares|camadas|sinais|"
          r"passos|decisões|lições|partes|formas|tipos|condições|peças|ideias|contas|provas|sensações|dimensões|"
          r"efeitos|mecanismos|momentos|níveis|consequências|causas|problemas)")
# Predicativo não anuncia: "podia ser três coisas diferentes" diz o que a variável era, não promete uma lista
# (27/11/2026, cap. 80, achado R3 do book-reviewer). O lookbehind tira só o número que vem logo depois de "ser".
RE_ANUNCIO = re.compile(r"(?<!\bser\s)\b" + _NUM + r"\s+" + _COISA + r"\b", re.I)
RE_ORDINAL = re.compile(r"^(?:[\"“(*_]*)(?:[AO]\s+)?(?:primeir[oa]|segund[oa]|terceir[oa]|quart[oa])\b[^.!?]{0,30}?(?::|,|\s+é\b)", re.I)

RE_REVELACAO = re.compile(r":\s+(?![\"“])")
RE_APOSTO = re.compile(r", (?:que é|que são|a de que|o de que|o que)\b", re.I)
RE_ROTULO = re.compile(r"^\*\*[^*]+\*\*")
RE_ROTULO_CAIXA = re.compile(r"^\*\*(?:Honestidade|Caso real|Para quem|Analogia)")
_ITEM = r"[\wÀ-ÿ`\"“”./-]+(?: [\wÀ-ÿ`\"“”./-]+){0,3}"
RE_SERIE = re.compile(_ITEM + r"(?:, " + _ITEM + r")+,? (?:e|ou) " + _ITEM)
RE_ARTIGO = re.compile(r"^(?:[\"“(*_]*)(?:O|A|Os|As|Um|Uma)\s")
RE_MARCADOR = re.compile(r"^(?:\d+\.\s+|[-*]\s+(?:\[[ xX]\]\s+)?)")   # "1. ", "- ", "- [ ] ": não é frase
RE_CAIXA = re.compile(r"^:::+\s*\{\.caso-real[^}]*\}\n(.*?)^:::+\s*$", re.S | re.M)
RE_ROTULO_CASO = re.compile(r"^\*\*[^*]*\*\*")

# "bold sprinkled mid-sentence for emphasis" (no-ai-slop › Formatting slop). Negrito legítimo do guia: rótulo que
# abre parágrafo ou item (já medido), frase-regra do capítulo (negrito inteiro) e termo definido logo depois de `:`
# ou `—`. O que sobra é ênfase decorativa, e ela é marca: em 27/09/2026 o piloto aprovado media 0,4 e 0,0 por mil
# enquanto o cap. 12 media 9,2.
RE_NEGRITO = re.compile(r"\*\*([^*\n]{1,120})\*\*")
RE_NEG_DECORATIVO = re.compile(r"^[^A-Za-zÀ-ÿ]*\d|^[\wÀ-ÿ%-]+$")   # número, percentual ou palavra única
# "interpretive metadiscourse" (no-ai-slop): a frase que sai do assunto para dizer ao leitor o que notar. Junta a
# `repare n[oa]s?`, que já era molde entre capítulos, o resto da família. "como se vê em/no/na X" é remissão, fica.
RE_METADISCURSO = re.compile(
    r"\b(?:repare\s+(?:n[oa]s?|que)|note\s+que|perceba\s+que|veja\s+bem"
    r"|vale\s+(?:a\s+pena\s+)?(?:notar|observar|destacar|dizer|lembrar)"
    r"|o\s+ponto\s+(?:aqui\s+)?é|em\s+outras\s+palavras|isso\s+(?:importa|muda\s+tudo)"
    r"|como\s+se\s+vê(?!\s+(?:em|n[oa]s?)\b))\b", re.I)


def travessao_em_caixas(texto):
    """Travessões dentro das caixas `.caso-real`, fora do rótulo em negrito. O gate não barra; o relatório mostra.
    As caixas ficaram com ~22 por mil enquanto a prosa revisada ia a zero (20/09/2026) — ilha de texto de máquina
    dentro do artefato de prova. A sintaxe delas se reescreve; o fato, a fonte, o número e o atributo, não."""
    pal = tr = 0
    for corpo in RE_CAIXA.findall(texto):
        corpo = RE_ROTULO_CASO.sub("", corpo.strip())
        pal += len(re.findall(r"[\wÀ-ÿ]+", corpo))
        tr += corpo.count("—")
    return (1000.0 * tr / pal) if pal else 0.0


RE_VERBETE = re.compile(r"^(?:[-*]\s+|\d+\.\s+)?\*\*[^*]+\*\*\s+—\s")
RE_NEGRITO_INTEIRO = re.compile(r"^\W*\*\*.+\*\*\W*$")

# expressão → (máx. por arquivo, máx. de arquivos revisados em que pode aparecer)
MOLDES = {
    r"\ba cena é composta\b": (1, 1),
    r"\brepare n[oa]s?\b": (1, 3),
    r"\bé por isso que\b": (1, 4),
    r"\bcabem? (?:numa|em uma|em) (?:frase|linha|palavra)\b": (1, 3),
    r"\bnão estou sozinho\b|\bnão é só (?:experiência|impressão)\b|\bnão é impressão sua\b": (1, 1),
}
# 4-gramas que são nome de coisa, não tique (só para a descoberta do --report)
MOLDES_OK = ("checklist de saída", "de saída deste capítulo", "serviço de enriquecimento", "o laboratório do",
             "caso real", "para quem é", "a cena é")   # o último já é barrado em MOLDES


def _sem_caso_real(texto):
    """Caixa `.caso-real` é evidência conferida na fonte e epígrafe é citação assinada: não se reescrevem por voz."""
    return re.sub(r"^:::+\s*\{\.(?:caso-real|epigrafe)[^}]*\}.*?^:::+\s*$", lambda m: "\n" * m.group(0).count("\n"),
                  texto, flags=re.S | re.M)


def _verbatims():
    if not VERBATIM.exists():
        return []
    return [l.strip() for l in VERBATIM.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]


def _sem_verbatim(p, frases_dele):
    plano = re.sub(r"\s+", " ", p)
    for f in frases_dele:
        plano = plano.replace(f, "")
    return plano


def _palavras(s):
    return re.findall(r"[\wÀ-ÿ]+(?:-[\wÀ-ÿ]+)*", s)


def _limpo(p):
    return RE_CODE.sub("X", RE_CITACAO.sub("", p))


def _spans(p):
    """Trechos de antítese num parágrafo, com sobreposições fundidas."""
    achados = [m.span() for rx in RE_ANTITESE for m in rx.finditer(p)]
    pos = 0
    for f in frases(p, corta_dois_pontos=False, min_palavras=1):
        i = p.find(f[:25], pos)
        if i >= 0:
            pos = i
            if RE_ABRE_NEGANDO.match(f):
                achados.append((i, i + min(len(f), 60)))
    fundidos = []
    for a, b in sorted(achados):
        if fundidos and a <= fundidos[-1][1]:
            fundidos[-1] = (fundidos[-1][0], max(b, fundidos[-1][1]))
        else:
            fundidos.append((a, b))
    return fundidos


def _trecho(p, a, b, margem=30):
    return re.sub(r"\s+", " ", p[max(0, a - margem):min(len(p), b + margem)]).strip()


def medir_texto(texto, nome="<texto>"):
    texto = _sem_caso_real(texto)
    achados, tamanhos = [], []
    n_pal = trav = pontuacao = antitese = anuncio = fechos = longas = virgula_e = 0
    revel = aposto = rotulos = pares = series = artigo = negrito = meta = 0
    dele = _verbatims()
    for ini, bruto in paragrafos(texto):
        bruto = _sem_verbatim(bruto, dele)
        if not re.sub(r"[\W_]+", "", bruto):
            continue
        p = _limpo(bruto)
        item = bool(re.match(r"(\d+\.\s|- |\* )", p))
        n_pal += len(_palavras(p))
        t = p.count("—") - (1 if RE_VERBETE.match(p) else 0)
        trav += t
        pontuacao += t + len(re.findall(r":(?=\s|$)", p)) + p.count(";")
        for a, b in _spans(p):
            antitese += 1
            achados.append((ini, "antítese", _trecho(p, a, b)))
        for m in RE_ANUNCIO.finditer(p):
            anuncio += 1
            achados.append((ini, "anúncio numerado", _trecho(p, *m.span())))
        if not item and RE_ROTULO.match(p) and not RE_ROTULO_CAIXA.match(p):
            rotulos += 1
            achados.append((ini, "rótulo em negrito", p[:60]))
        for m_ in RE_APOSTO.finditer(p):
            aposto += 1
            achados.append((ini, "revelação em aposto", _trecho(p, *m_.span(), 40)))
        fs = frases(RE_MARCADOR.sub("", bruto), corta_dois_pontos=False, min_palavras=1)
        anterior = 99
        for f in fs:
            n = len(_palavras(f))
            tamanhos.append(n)
            if n <= 8 and anterior <= 8:
                pares += 1
                achados.append((ini, "par de frases curtas", f[:70]))
            anterior = n
            series += len(RE_SERIE.findall(_limpo(f)))
            artigo += 1 if RE_ARTIGO.match(f) else 0
            if RE_REVELACAO.search(f) and not f.rstrip().endswith(":"):
                revel += 1
                achados.append((ini, "dois-pontos de revelação", _trecho(f, *RE_REVELACAO.search(f).span(), 45)))
            if re.search(r", e\s", f):
                virgula_e += 1
                achados.append((ini, 'vírgula + "e"', _trecho(f, *re.search(r", e\s", f).span(), 40)))
            if RE_ORDINAL.match(f):
                anuncio += 1
                achados.append((ini, "anúncio numerado", f[:70]))
            for m_ in RE_METADISCURSO.finditer(f):
                meta += 1
                achados.append((ini, "metadiscurso", _trecho(f, *m_.span(), 40)))
            fs_ = f.strip()
            for m_ in RE_NEGRITO.finditer(fs_):
                if m_.start() <= 2 or fs_[:m_.start()].rstrip().endswith((":", "—", "-")):
                    continue          # rótulo/item, ou termo definido: negrito do guia
                if RE_NEG_DECORATIVO.match(m_.group(1).strip()):
                    negrito += 1
                    achados.append((ini, "negrito decorativo", _trecho(fs_, *m_.span(), 40)))
            if f.count("—") > MAX_TRAVESSOES_FRASE:
                achados.append((ini, f"{f.count('—')} travessões numa frase", f[:90] + "…"))
            elif "—" in f and not RE_VERBETE.match(f):
                achados.append((ini, "travessão", _trecho(f, f.index("—"), f.index("—") + 1, 45)))
            if n > MAX_PALAVRAS_FRASE:
                longas += 1
                achados.append((ini, f"frase de {n} palavras", f[:70] + "…"))
        if not item and len(fs) >= 3:
            ult = fs[-1].strip()
            if (len(_palavras(ult)) <= MAX_PALAVRAS_FECHO and not ult.endswith(":")
                    and not RE_NEGRITO_INTEIRO.match(ult)):
                fechos += 1
                achados.append((ini, "fecho curto", ult))
    k = n_pal / 1000.0 or 1.0
    m = dict(nome=nome, palavras=n_pal, trav=trav / k, pont=pontuacao / k, anti=antitese / k, anun=anuncio / k,
             fechos=fechos, longas=100.0 * longas / len(tamanhos) if tamanhos else 0.0,
             virg=100.0 * virgula_e / len(tamanhos) if tamanhos else 0.0,
             revel=100.0 * revel / len(tamanhos) if tamanhos else 0.0, aposto=aposto / k, rotulos=rotulos,
             negrito=negrito / k, meta=meta / k,
             pares=pares, series=series / k, artigo=100.0 * artigo / len(tamanhos) if tamanhos else 0.0,
             media=statistics.mean(tamanhos) if tamanhos else 0.0,
             dp=statistics.pstdev(tamanhos) if len(tamanhos) > 1 else 0.0, achados=achados, moldes={})
    m["cv"] = m["dp"] / m["media"] if m["media"] else 0.0
    m["caixa"] = 0.0
    baixo = " ".join(_limpo(p).lower() for _, p in paragrafos(texto))
    for rx in MOLDES:
        m["moldes"][rx] = len(re.findall(rx, baixo))
    return m


def erros_de(m):
    e, n = [], m["nome"]
    apendice = bool(re.match(r"9\d-", pathlib.Path(n).name))   # frase e remissão do apêndice: check-apendice.py
    if m["trav"] > MAX_TRAVESSAO_POR_MIL:
        e.append(f"{n}: {m['trav']:.1f} travessões por mil palavras (máx. {MAX_TRAVESSAO_POR_MIL:.0f})")
    if not apendice and m["pont"] > MAX_PONTUACAO_POR_MIL:
        e.append(f"{n}: {m['pont']:.1f} de — + : + ; por mil (máx. {MAX_PONTUACAO_POR_MIL:.0f}) — o travessão migrou?")
    if m["anti"] > MAX_ANTITESE_POR_MIL:
        e.append(f"{n}: {m['anti']:.1f} antíteses corretivas por mil (máx. {MAX_ANTITESE_POR_MIL:.0f})")
    if not apendice and m["anun"] > MAX_ANUNCIO_POR_MIL:
        e.append(f"{n}: {m['anun']:.1f} anúncios numerados por mil (máx. {MAX_ANUNCIO_POR_MIL:.0f})")
    if not apendice and m["fechos"] > MAX_FECHOS_CURTOS:
        e.append(f"{n}: {m['fechos']} parágrafos fecham em frase ≤ {MAX_PALAVRAS_FECHO} palavras (máx. {MAX_FECHOS_CURTOS})")
    if not apendice and m["longas"] > MAX_PCT_FRASE_LONGA:
        e.append(f"{n}: {m['longas']:.1f} % das frases acima de {MAX_PALAVRAS_FRASE} palavras (máx. {MAX_PCT_FRASE_LONGA:.0f} %)")
    if not apendice and m["virg"] > MAX_PCT_VIRGULA_E:
        e.append(f"{n}: {m['virg']:.0f} % das frases com \", e\" (máx. {MAX_PCT_VIRGULA_E:.0f} %) — o travessão voltou como vírgula?")
    if not apendice and m["revel"] > MAX_PCT_REVELACAO:
        e.append(f"{n}: {m['revel']:.0f} % das frases com dois-pontos de revelação (máx. {MAX_PCT_REVELACAO:.0f} %)")
    if not apendice and m["aposto"] > MAX_APOSTO_POR_MIL:
        e.append(f"{n}: {m['aposto']:.1f} revelações em aposto (\", que é\", \", a de que\", \", o que\") por mil (máx. {MAX_APOSTO_POR_MIL:.0f})")
    if not apendice and m["rotulos"] > MAX_ROTULOS:
        e.append(f"{n}: {m['rotulos']} parágrafos abertos por rótulo em negrito (máx. {MAX_ROTULOS})")
    if not apendice and m["pares"] > MAX_PARES_CURTOS:
        e.append(f"{n}: {m['pares']} pares de frases curtas seguidas (máx. {MAX_PARES_CURTOS}) — staccato")
    if m["negrito"] > MAX_NEGRITO_POR_MIL:
        e.append(f"{n}: {m['negrito']:.1f} negritos decorativos no meio da frase por mil (máx. {MAX_NEGRITO_POR_MIL:.0f}) — negrito é rótulo, frase-regra ou termo definido")
    if m["meta"] > MAX_METADISCURSO_POR_MIL:
        e.append(f"{n}: {m['meta']:.1f} metadiscursos por mil (máx. {MAX_METADISCURSO_POR_MIL:.1f}) — a frase sai do assunto para dizer ao leitor o que notar")
    if not apendice and m["palavras"] >= 500 and MIN_CV_FRASE <= m["cv"] < AVISO_CV_FRASE:
        print(f"{n}: aviso: variação do tamanho de frase {m['cv']:.2f} (dp {m['dp']:.1f} ÷ média {m['media']:.1f}), entre o piso {MIN_CV_FRASE:.2f} e {AVISO_CV_FRASE:.2f} — peça a leitura de ritmo ao detector-de-voz", file=sys.stderr)
    if not apendice and m["palavras"] >= 500 and m["cv"] < MIN_CV_FRASE:
        e.append(f"{n}: variação do tamanho de frase {m['cv']:.2f} (dp {m['dp']:.1f} ÷ média {m['media']:.1f}; piso {MIN_CV_FRASE:.2f}) — toda frase com o mesmo fôlego")
    for ini, marca, trecho in m["achados"]:
        if marca.endswith("travessões numa frase"):
            e.append(f"{n}:{ini}: {marca} (máx. {MAX_TRAVESSOES_FRASE}): {trecho}")
    for rx, (por_arquivo, _) in MOLDES.items():
        if m["moldes"][rx] > por_arquivo:
            e.append(f"{n}: molde /{rx}/ {m['moldes'][rx]}× (máx. {por_arquivo} por arquivo)")
    return e


def revisados():
    if not REVISADOS.exists():
        return set()
    return {l.strip() for l in REVISADOS.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")}


def descobrir_moldes(arquivos, minimo=5):
    """Abertura de frase (3 palavras) e 4-grama presentes em ≥ `minimo` capítulos (00–16). Só informa."""
    ab, ng = collections.defaultdict(set), collections.defaultdict(set)
    for f in arquivos:
        nome = pathlib.Path(f).name
        if not re.match(r"[01]\d-", nome):
            continue
        for _, bruto in paragrafos(pathlib.Path(f).read_text(encoding="utf-8")):
            for fr in frases(bruto, corta_dois_pontos=False, min_palavras=3):
                w = [x.lower() for x in _palavras(_limpo(fr))]
                ab[" ".join(w[:3])].add(nome[:2])
                for i in range(len(w) - 3):
                    ng[" ".join(w[i:i + 4])].add(nome[:2])
    def _filtra(d):
        return sorted(((k, len(v)) for k, v in d.items() if len(v) >= minimo and not re.search(r"\d", k)
                       and not any(ok in k for ok in MOLDES_OK)), key=lambda x: -x[1])
    return _filtra(ab), _filtra(ng)


def invariantes(texto):
    sem_codigo = re.sub(r"```.*?```", "", texto, flags=re.S)
    corpo = re.sub(r"\A---.*?\n---\s*\n", "", sem_codigo, flags=re.S)
    sem_remissao = re.sub(r"\b(?:cap[ií]tulos?|apêndices?|seç(?:ão|ões)|partes?)\s+[\dIVX.]+(?:\s*(?:,|e|a)\s*[\dIVX.]+)*", "",
                          RE_CITACAO.sub("", RE_CODE.sub("", corpo)), flags=re.I)
    c = collections.Counter
    return {
        "front matter": c([re.match(r"\A---.*?\n---", texto, flags=re.S).group(0)] if texto.startswith("---") else []),
        "citações": c(RE_CITACAO.findall(corpo)),
        "números": c(re.findall(r"(?<![\w.])\d[\d.,]*\d|(?<![\w.])\d", sem_remissao)),
        "diretivas": c(re.sub(r"\s+", " ", d) for d in re.findall(r"<!--.*?-->", corpo, flags=re.S)),
        "caixas": c(re.findall(r"^:::+\s*\{[^}]*\}", corpo, flags=re.M)),
        "figuras": c(re.findall(r"^!\[.*$", corpo, flags=re.M)),
    }


def cmd_invariantes(ref, arquivos):
    total = 0
    for f in arquivos:
        antes = subprocess.run(["git", "show", f"{ref}:{f}"], capture_output=True, text=True, check=True).stdout
        a, d = invariantes(antes), invariantes(pathlib.Path(f).read_text(encoding="utf-8"))
        for chave in a:
            for item, n in (a[chave] - d[chave]).items():
                print(f"{f}: {chave}: SAIU {n}× {item[:120]!r}"); total += 1
            for item, n in (d[chave] - a[chave]).items():
                print(f"{f}: {chave}: ENTROU {n}× {item[:120]!r}"); total += 1
    print(f"check-voz --invariantes ({ref}): {total} diferença(s)")
    return 1 if total else 0


MUTANTES = {
    "travessão": "O agente produz — e produz rápido — o que levaria uma tarde. Quem revisa — sempre alguém — lê tudo. "
                 "A fila cresce — e ninguém percebe — até o prazo. O gargalo muda — de lugar — e continua ali.",
    "três travessões numa frase": "O revisor lê a descrição — escrita pelo agente — e aprova o diff — sem abrir o arquivo.",
    "antítese": "Ela é uma alegação a verificar, não uma fonte de verdade. O problema não é o tempo do revisor. "
                "Não é rigor por vaidade. A descrição não é lixo; é contexto para quem revisa.",
    "anúncio numerado": "Três propriedades o definem. Primeira: é outro agente. Duas frases desse arquivo carregam o resto.",
    "fecho curto": " ".join(["O time mediu a fila durante um mês inteiro e anotou cada espera. A espera média passou de um dia "
                             "para quatro quando o agente entrou. Fila é custo."] * 1),
    "molde": "A cena é composta. A cena é composta; o padrão, não.",
    "fôlego igual": " ".join(["O revisor abre o diff de manhã cedo e lê cada arquivo com calma."] * 45),
    "dois-pontos de revelação": "Sobra uma regra de processo: revisor que conserta vira coautor. O rigor tem motivo: pedir evidência e "
                                "não aceitar a mesma exigência seria carimbo. Nascem do mesmo lugar: quem afirma é quem fez.",
    "revelação em aposto": "O revisor lê a descrição, que é a parte mais enganosa do PR. Sobra uma regra, a de que coautor não revisa. "
                           "O placar é pequeno, o que mostra pouco.",
    "rótulo em negrito": "**É outro agente.** Ele lê e aponta o que achou no diff do PR.\n\n**O checklist é do repositório.** Ele muda "
                         "com o time e com os incidentes que o time teve.",
    "staccato": "Os dois medem revisão humana. O repórter pode ser cuidadoso. Aqui basta o princípio. Lista genérica não entra. "
                "Achado sem isso volta. Os erros são pequenos.",
    "vírgula + e": "O repórter relê, e a revisão continua existindo. O revisor lê o diff, e o autor espera. O time mede a fila, "
                   "e ninguém olha o número. A fila cresce durante a semana inteira sem que alguém perceba o motivo.",
    "negrito decorativo": "A espera média passou de um dia para **quatro** depois que o agente entrou na fila. O revisor "
                          "humano **nunca** abriu o arquivo, e o diff subiu do mesmo jeito para a produção do cliente.",
    "metadiscurso": "Repare no que o gate local não faz com o diff que chega do agente. Vale notar que a fila cresceu no "
                    "mesmo mês. Em outras palavras, a espera dobrou sem que ninguém do time olhasse o número.",
}


def selftest():
    falhas = 0
    limpo = ("O time mediu a fila de revisão durante um mês e anotou cada espera. Quando o agente entrou, a espera média "
             "passou de um dia para quatro, porque cada PR chegava maior e a mesma pessoa continuava lendo todos. "
             "Reduzir o tamanho do PR resolveu metade do atraso. A outra metade só cedeu quando um segundo revisor "
             "passou a olhar os contratos antes da leitura humana, com a lista do que exigia decisão de gente.")
    m = medir_texto(limpo)
    ruins = [x for x in m["achados"]]
    if ruins or any(m["moldes"].values()):
        print(f"selftest: o parágrafo limpo acusou {ruins}"); falhas += 1
    predicativo = ("Passei uma madrugada de incidente lendo um código em que a variável se chamava data e podia ser três "
                   "coisas diferentes, e ninguém do time sabia dizer qual delas estava ali naquela hora.")
    if any(a[1] == "anúncio numerado" for a in medir_texto(predicativo)["achados"]):
        print("selftest: 'podia ser três coisas' foi lido como anúncio numerado"); falhas += 1
    for nome, texto in MUTANTES.items():
        m = medir_texto((texto + "\n\n") * (MAX_FECHOS_CURTOS + 1 if nome == "fecho curto" else 1))
        pegou = {
            "travessão": m["trav"] > MAX_TRAVESSAO_POR_MIL,
            "três travessões numa frase": any(a[1].endswith("travessões numa frase") for a in m["achados"]),
            "antítese": sum(1 for a in m["achados"] if a[1] == "antítese") >= 4,
            "anúncio numerado": sum(1 for a in m["achados"] if a[1] == "anúncio numerado") >= 3,
            "fecho curto": m["fechos"] > MAX_FECHOS_CURTOS,
            "molde": m["moldes"][r"\ba cena é composta\b"] > 1,
            "vírgula + e": m["virg"] > MAX_PCT_VIRGULA_E,
            "dois-pontos de revelação": m["revel"] > MAX_PCT_REVELACAO,
            "revelação em aposto": m["aposto"] > MAX_APOSTO_POR_MIL,
            "rótulo em negrito": m["rotulos"] > MAX_ROTULOS,
            "staccato": m["pares"] > MAX_PARES_CURTOS,
            "fôlego igual": m["palavras"] >= 500 and m["cv"] < MIN_CV_FRASE,
            "negrito decorativo": m["negrito"] > MAX_NEGRITO_POR_MIL,
            "metadiscurso": m["meta"] > MAX_METADISCURSO_POR_MIL,
        }[nome]
        print(f"selftest: mutante '{nome}': {'pego' if pegou else 'ESCAPOU'}")
        falhas += 0 if pegou else 1
    print(f"check-voz --selftest: {falhas} falha(s)")
    return 1 if falhas else 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    if "--invariantes" in argv:
        i = argv.index("--invariantes")
        return cmd_invariantes(argv[i + 1], [a for a in argv[i + 2:] if not a.startswith("--")])
    arquivos = [a for a in argv if not a.startswith("--")]
    medidas = []
    for f in arquivos:
        bruto = pathlib.Path(f).read_text(encoding="utf-8")
        m = medir_texto(bruto, f)
        m["caixa"] = travessao_em_caixas(bruto)
        medidas.append(m)
    if "--achados" in argv:
        for m in medidas:
            for ini, marca, trecho in m["achados"]:
                print(f"{m['nome']}:{ini} · {marca} · {trecho}")
        return 0
    rev = revisados()
    if "--report" in argv:
        print(f"{'arquivo':34} {'pal':>6} {'—/mil':>6} {'—:;/mil':>8} {'anti/mil':>9} {'anún/mil':>9} {'fechos':>7} {'>40 %':>6} {', e %':>6} {': rev %':>8} {'apos/mil':>9} {'rót':>4} {'neg/mil':>8} {'met/mil':>8} {'pares':>6} {'sér/mil':>8} {'art %':>6} {'média':>6} {'dp':>5} {'cv':>5} {'cx —/mil':>9} {'erros':>6}  catraca")
        for m in medidas:
            nome = pathlib.Path(m["nome"]).name
            print(f"{nome[:34]:34} {m['palavras']:6d} {m['trav']:6.1f} {m['pont']:8.1f} {m['anti']:9.1f} {m['anun']:9.1f} "
                  f"{m['fechos']:7d} {m['longas']:6.1f} {m['virg']:6.1f} {m['revel']:8.1f} {m['aposto']:9.1f} {m['rotulos']:4d} {m['negrito']:8.1f} {m['meta']:8.1f} {m['pares']:6d} {m['series']:8.1f} {m['artigo']:6.1f} {m['media']:6.1f} {m['dp']:5.1f} {m['cv']:5.2f} {m['caixa']:9.1f} {len(erros_de(m)):6d}  "
                  f"{'revisado' if nome in rev else '—'}")
        ab, ng = descobrir_moldes(arquivos)
        print("\naberturas de frase em ≥ 5 capítulos: " + (", ".join(f"{k} ({n})" for k, n in ab[:25]) or "nenhuma"))
        print("4-gramas em ≥ 5 capítulos: " + (", ".join(f"{k} ({n})" for k, n in ng[:25]) or "nenhum"))
        for rx, (_, max_arq) in MOLDES.items():
            onde = [pathlib.Path(m["nome"]).name[:2] for m in medidas if m["moldes"][rx]]
            print(f"molde /{rx}/: {len(onde)} arquivo(s) {onde} (máx. {max_arq} entre os revisados)")
        return 0
    total, barrados = 0, [m for m in medidas if pathlib.Path(m["nome"]).name in rev]
    for m in barrados:
        for e in erros_de(m):
            print(e); total += 1
    for rx, (_, max_arq) in MOLDES.items():
        onde = [pathlib.Path(m["nome"]).name for m in barrados if m["moldes"][rx]]
        if len(onde) > max_arq:
            print(f"molde /{rx}/ em {len(onde)} arquivos revisados (máx. {max_arq}): {', '.join(onde)}"); total += 1
    print(f"check-voz: {total} erro(s) em {len(barrados)} arquivo(s) revisado(s); {len(medidas) - len(barrados)} só no relatório (make voz)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
