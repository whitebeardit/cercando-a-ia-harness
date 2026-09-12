#!/usr/bin/env python3
"""Gate: o comando IMPRESSO numa captura é o comando EXECUTADO.

Duas vezes o mesmo defeito passou por todos os outros gates e por revisões independentes: o gerador
imprime `$ git ls-tree … agents/` e executa `git ls-tree … agents/ | sed … | tr …`. Quem copia o
comando do livro recebe uma saída diferente da que o painel mostra — e a evidência deixa de provar
o que afirma. Este gate compara, bloco a bloco, o que o `echo` imprime com o que o subshell roda.

Duas formas conferidas:
  1. `echo "\\$ CMD"` em linha própria, seguido de `( cd …; CMD )`, com ou sem `|| tratamento` —
     a forma dos blocos do kit;
  2. `{ echo "\\$ CMD   # carimbo"; CMD; } > arquivo` na mesma linha — a forma das capturas deste
     repositório. A primeira versão do gate só via a forma 1 e listava a 2 como "não conferida":
     16 de 24 blocos. Foi por aí que um `| cut -c1-140` escondido cortou o `settings.json` do
     cap. 4 no meio de três strings, e outras três capturas junto, sem que nenhum gate acendesse —
     a lição L-012 reincidiu exatamente no lugar que o gate declarava não cobrir.

Duas comparações por bloco: os ESTÁGIOS do pipeline (o programa de cada um) e os ARGUMENTOS do
comando inteiro. A segunda existe desde 10/09/2026: a revisão externa do apêndice A mostrou que o
painel imprimia `git clone … https://github.com/…` e o script executava `git clone … "$K"` (o
clone local do kit), e o gate aprovava porque `git` = `git`. Aspas saem dos dois lados;
redirecionamentos (`2>&1`, `2>/dev/null`, `>arquivo`) são ignorados, porque não mudam a saída que
o painel mostra — o que o leitor vê a mais no terminal é o texto que tem de dizer; variáveis não
são expandidas: `$R` bate com `$R`, e uma literal de um lado contra uma variável do outro é erro,
que é exatamente o caso do clone. E o gate prova que enxerga antes de julgar: roda contra dois mutantes
— a URL impressa contra o caminho executado, e a cadeia `&&` impressa com só o primeiro comando
executado — e só segue se reprovar cada um (L-030: gate que só sabe dizer "zero erros" precisa de um
mutante).

Fora da cobertura (contados e listados como NÃO CONFERIDOS): bloco com laço, com várias linhas ou
cujo comando impresso já contém `;`. Ausência de erro ali não é prova de que os blocos batem.

Uso: python3 tools/check-capturas.py [tools/capture-tree.sh]
"""
import pathlib, re, sys

def divide_fora(s, sep):
    """Divide em `sep` (um caractere) só FORA de aspas.

    Dentro de aspas duplas, `\\x` é um par de escape — o `\\"` de um `printf` não fecha a string;
    dentro de aspas simples nada escapa. Sem isso, `"describe\\(|it\\("` virava dois estágios."""
    partes, atual, aspa, i = [], [], None, 0
    while i < len(s):
        ch = s[i]
        if aspa:
            if aspa == '"' and ch == "\\" and i + 1 < len(s):
                atual.append(ch); atual.append(s[i + 1]); i += 2; continue
            atual.append(ch)
            if ch == aspa: aspa = None
        elif ch in "\"'":
            aspa = ch; atual.append(ch)
        elif ch == sep:
            partes.append("".join(atual)); atual = []
        else:
            atual.append(ch)
        i += 1
    partes.append("".join(atual))
    return partes

def ate_operador(s, op):
    """O que vem antes de `op` (`||`, `&&`) fora de aspas: `… 2>&1 || rc=$?` executa um comando só;
    o resto é tratamento de erro do bloco, não estágio."""
    fora, aspa, i = [], None, 0
    while i < len(s):
        ch = s[i]
        if aspa:
            if aspa == '"' and ch == "\\" and i + 1 < len(s):
                fora.append(ch); fora.append(s[i + 1]); i += 2; continue
            if ch == aspa: aspa = None
        elif ch in "\"'":
            aspa = ch
        elif s.startswith(op, i):
            break
        fora.append(ch); i += 1
    return "".join(fora)

def estagios(cmd):
    r"""Sequência de estágios do pipeline, cada um pelo seu primeiro token.

    Divide em `|` apenas FORA de aspas: `sed 's|^\.|~/DEV|'` usa a barra como delimitador do
    próprio sed e não é um estágio novo. Quebrar isso produziria erro onde não há."""
    cmd = ate_operador(ate_operador(cmd, "||"), "&&")
    fora = []
    for parte in divide_fora(cmd, "|"):
        toks = parte.strip().split()
        if toks:
            fora.append(toks[0])
    return fora

REDIRECIONAMENTO = re.compile(r"^\d*[<>]{1,2}")   # 2>&1 · 2>/dev/null · >arquivo · <arquivo · &>x

def argumentos(cmd):
    """Os tokens do comando inteiro — programa E argumentos de cada estágio — sem aspas e sem
    redirecionamentos. É o que pega uma URL impressa contra um caminho executado. Variáveis ficam
    como texto: o gate não expande nada; exige que os dois lados usem a MESMA variável. Corta só
    em `||` (tratamento de erro do bloco): uma cadeia `a && b` impressa é o que o leitor digita
    inteira, então `b` também é comparado — a rodada 8 do apêndice A mostrou que, cortando em
    `&&`, `mkdir alvo && cd /outro && rm -rf tudo` impresso passava com `mkdir alvo` executado."""
    cmd = ate_operador(cmd, "||")
    fora = []
    for parte in divide_fora(cmd, "|"):
        for tok in parte.split():
            tok = tok.strip("\"'")
            if tok and not REDIRECIONAMENTO.match(tok):
                fora.append(tok)
    return fora

def desescapa(s):
    """O que o `echo "…"` imprime: dentro de aspas duplas o bash resolve `\\"`, `\\\\`, `\\$` e `` \\` ``."""
    return re.sub(r'\\([\\"$`])', r"\1", s)

def sem_comentario(impresso):
    return re.sub(r"\s{2,}#.*$", "", impresso).strip()

# forma 2: `{ echo "\$ CMD   # carimbo"; CMD; } > arquivo` — tudo na mesma linha
INLINE = re.compile(r'\{\s*echo "\\\$ ((?:[^"\\]|\\.)*)"\s*;\s*(.*)\}\s*>\s*\S+')

def compara(impresso, executado, linha):
    ei, ee = estagios(impresso), estagios(executado)
    if len(ee) > len(ei) and ee[:len(ei)] == ei:
        extra = " | ".join(ee[len(ei):])
        return (f"linha {linha}: o executado tem estágio a mais que o impresso "
                f"(`{extra}`) — quem copiar o comando do livro verá outra saída")
    if ei != ee:
        return f"linha {linha}: impresso `{' | '.join(ei)}` ≠ executado `{' | '.join(ee)}`"
    ai, ae = argumentos(impresso), argumentos(executado)
    if ai != ae:
        return (f"linha {linha}: os argumentos diferem — impresso `{' '.join(ai)}` ≠ executado "
                f"`{' '.join(ae)}` (aspas e redirecionamentos ignorados)")
    return None

def confere_texto(linhas):
    erros, conferidos, pulados = [], 0, []
    i = 0
    while i < len(linhas):
        m = re.match(r'^\s*echo "\\\$ (.+)"\s*$', linhas[i])
        if not m:
            mi = INLINE.search(linhas[i])
            if mi:
                impresso = sem_comentario(desescapa(mi.group(1)))
                bloco = mi.group(2).strip().rstrip(";").strip()
                segmentos = [s.strip() for s in divide_fora(bloco, ";") if s.strip()]
                if impresso.startswith("#"):
                    i += 1; continue
                if len(divide_fora(impresso, ";")) > 1:
                    pulados.append((i + 1, "[inline, composto] " + impresso[:44]))
                    i += 1; continue
                primeiro = impresso.split()[0] if impresso.split() else ""
                alvo = next((s for s in segmentos if s.split() and s.split()[0] == primeiro), None)
                if alvo is None:
                    pulados.append((i + 1, "[inline, sem par] " + impresso[:44]))
                    i += 1; continue
                conferidos += 1
                e = compara(impresso, alvo, i + 1)
                if e: erros.append(e)
                i += 1; continue
            # `echo "\$ …"` solto numa linha composta (laço, bloco de várias linhas): fica listado,
            # para que "não conferido" seja a ausência declarada, não a silenciosa.
            for mx in re.finditer(r'echo "\\\$ (.+?)"', linhas[i]):
                imp = mx.group(1).strip()
                if not imp.startswith("#"):
                    pulados.append((i + 1, "[inline] " + imp[:48]))
            i += 1
            continue
        impresso = sem_comentario(desescapa(m.group(1)))
        # o subshell já faz o `cd`; o comando impresso pode trazê-lo à vista do leitor
        impresso = re.sub(r"^cd\s+\S+\s*&&\s*", "", impresso)
        if impresso.startswith("#"):          # linha de comentário dentro do painel
            i += 1
            continue
        # o executado é a próxima linha não vazia
        j = i + 1
        while j < len(linhas) and not linhas[j].strip():
            j += 1
        alvo = linhas[j] if j < len(linhas) else ""
        e = re.match(r'^\s*\(\s*cd\s+\S+;\s*(.+?)\s*\)\s*(\|\|.*)?$', alvo)
        if not e:
            pulados.append((i + 1, impresso[:58]))
            i = j
            continue
        conferidos += 1
        erro = compara(impresso, e.group(1).strip(), i + 1)
        if erro: erros.append(erro)
        i = j
    return erros, conferidos, pulados

def confere(path):
    return confere_texto(pathlib.Path(path).read_text(encoding="utf-8").split("\n"))

# Mutantes: defeitos reais, em duas linhas cada. Se o gate não reprovar cada um, ele não está lendo o que
# diz ler — e não tem o direito de dizer "zero erros" do resto. (1) 10/09/2026: a URL impressa e o caminho
# local executado. (2) Rodada 8 do apêndice A: a cadeia `&&` impressa com só o primeiro comando executado.
MUTANTES = {
    "URL impressa, caminho local executado": [
        'echo "\\$ git clone -q --branch $R https://example.invalid/kit ../kit   # a tag que o livro fixa"',
        '( cd "$A/alvo"; git clone -q --branch "$R" "$K" ../kit ) || true',
    ],
    "cadeia && impressa, só o primeiro comando executado": [
        'echo "\\$ mkdir alvo && cd /outro/lugar && rm -rf tudo   # um diretório vazio"',
        '( cd "$A"; mkdir alvo )',
    ],
}

def prova_que_enxerga():
    for nome, linhas in MUTANTES.items():
        erros, conferidos, _ = confere_texto(linhas)
        if conferidos != 1 or len(erros) != 1:
            sys.exit(f"check-capturas: o mutante ({nome}) PASSOU — o gate não está lendo o que diz ler; "
                     "nada foi conferido")

if __name__ == "__main__":
    prova_que_enxerga()
    alvos = sys.argv[1:] or ["tools/capture-tree.sh"]
    tot_e = tot_c = 0
    for a in alvos:
        if not pathlib.Path(a).exists():
            print(f"check-capturas: {a} ausente — pulado", file=sys.stderr)
            continue
        erros, conf, pul = confere(a)
        for e in erros:
            print(f"check-capturas: {a}: {e}", file=sys.stderr)
        for ln, txt in pul:
            print(f"check-capturas: aviso: {a}:{ln} não conferido (bloco composto): $ {txt}…",
                  file=sys.stderr)
        tot_e += len(erros); tot_c += conf
    print(f"check-capturas: {tot_e} erro(s), {tot_c} bloco(s) conferido(s) (mutantes reprovados antes)")
    sys.exit(1 if tot_e else 0)
