"""Leitura das citações do livro e das chaves da tabela de referências — uma só, usada por `check-citations.py` e
`bibliografia.py`.

Até 13/09/2026 cada script lia do seu jeito, e os dois erravam em silêncio: o gate colhia como chave conhecida qualquer
`[…]` entre crases do arquivo inteiro (uma chave inventada fora da tabela e citada no livro passava com 0 erro; revisão
externa do apêndice H, reproduzido com mutante), e a regex de citação exigia maiúscula (onze citações nunca foram
conferidas; L-043). A lista impressa passou a depender de saber quais fichas o texto cita (D-H2), então a leitura
mora num lugar só: se ela mudar, muda para o gate e para a lista ao mesmo tempo.
"""
import collections, pathlib, re

# A chave pode começar por minúscula: `[tlc-spec-driven, 2026]`, `[ts-jest, 2026]`, `[dotnet test, 2026]`.
CIT = re.compile(r"(?<!\]\()\[([A-Za-z][^\[\]\n]*?,\s*\d{4}[a-z]?(?:;\s*[A-Za-z][^\[\]\n]*?,\s*\d{4}[a-z]?)*)\](?!\()")
# Citação partida entre linhas passa despercebida e reprova só depois do inject, com mensagem confusa:
# `[W3C Trace Context,\n2021]`. Aconteceu em 09/09/2026, quando um reenrolamento de parágrafo quebrou a linha.
PARTIDA = re.compile(r"\[[A-Za-z][^\[\]]{0,80}?\n[^\[\]]{0,80}?\d{4}[a-z]?\]")
FICHA = re.compile(r"\| `\[([^\]`]+)\]` \|")
# Chave · Citação · O que mede / diz · Verificado na fonte · O que NÃO diz · Confiança · Caps.
N_COLUNAS = 7


def celulas(linha):
    """As células de uma linha da tabela, respeitando `\\|` — a barra escapada que uma célula usa para conter `|`.
    Até 13/09/2026 a lista impressa dividia em todo `|`: cinco citações saíram cortadas no PDF (título de página com
    "| Microsoft Learn", comando com `| grep`), sem gate nenhum acender, e três linhas nem escapavam a barra, o que
    também quebrava a tabela Markdown (rodada 8 do book-reviewer do apêndice H; L-045)."""
    return [c.strip() for c in re.split(r"(?<!\\)\|", linha.strip().strip("|"))]


def linhas_da_tabela(refs):
    return [l for l in refs.split("\n") if l.startswith("| `[")]


def chaves_da_tabela(refs):
    """Só a primeira célula das linhas da tabela. Devolve (chaves na ordem, erros): linha malformada, linha com número
    de células diferente de N_COLUNAS e chave duplicada são erro, porque qualquer uma delas faz um script ler outra
    coisa que não a ficha."""
    chaves, erros = [], []
    for l in linhas_da_tabela(refs):
        m = FICHA.match(l)
        if m: chaves.append(m.group(1))
        else: erros.append(f"docs/referencias.md: linha de ficha malformada: {l[:60]!r}")
        n = len(celulas(l))
        if n != N_COLUNAS:
            erros.append(f"docs/referencias.md: {l[:40]!r} tem {n} células (esperado {N_COLUNAS}) — escape o | de dentro da célula como \\|")
    for k, n in collections.Counter(chaves).items():
        if n > 1: erros.append(f"docs/referencias.md: chave duplicada na tabela: [{k}] ({n}×)")
    return chaves, erros


def citacoes(texto):
    """As chaves citadas num arquivo, na ordem, fora dos blocos de código."""
    texto = re.sub(r"```.*?```", "", texto, flags=re.S)
    for m in CIT.finditer(texto):
        for key in m.group(1).split(";"):
            yield key.strip()


def citadas(root):
    """Conjunto das chaves citadas em book/*.md."""
    return {k for md in sorted((pathlib.Path(root) / "book").glob("*.md")) for k in citacoes(md.read_text(encoding="utf-8"))}
