#!/usr/bin/env python3
"""Roteiro de narração de um capítulo (audiolivro do livro completo; decisão do fundador, 06/12/2026).
Regras de escrita das falas e trocas: docs/audio-roteiro.md.

Lê o capítulo RESOLVIDO (build/md/NN-*.md) e o arquivo de áudio do capítulo (audio/NN.yaml) e grava
build/audio/NN-*.txt: um parágrafo por linha, só o que se fala. O texto do livro não muda.

O que o script faz sozinho: tira citação entre colchetes, marcação de ênfase e de código, número de seção;
lê a legenda no lugar da figura; lê as caixas (caso real, analogia, honestidade, para quem é técnico).
O que NÃO faz sozinho, e por isso reprova se faltar no audio/NN.yaml:
  - painel (código, terminal, arquivo, documento) e tabela: cada um precisa de uma `fala`;
  - trecho que não se lê em voz alta (caminho, comando, "abaixo", "acima"): precisa de uma troca em `trocas`.
Cada `chave` e cada `de` tem de casar exatamente uma vez — se o capítulo mudar, o roteiro reprova em vez de
envelhecer calado.

Uso: python3 tools/roteiro-audio.py 04            # grava e confere
     python3 tools/roteiro-audio.py 04 --pendencias   # lista o que falta, sem reprovar
"""
import glob
import os
import re
import sys

import yaml

PAINEL = ("codigo", "terminal", "arquivo", "documento")
CAIXA = ("caso-real", "tech", "analogia", "honesto")
NUM = ["zero", "um", "dois", "três", "quatro", "cinco", "seis", "sete", "oito", "nove", "dez"]
CIRC = {c: NUM[i + 1] for i, c in enumerate("①②③④⑤⑥⑦⑧⑨")}
MES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro",
       "novembro", "dezembro"]
SIMB = {" = ": " igual a ", "→": " leva a ", "≠": " diferente de ", "≥": " maior ou igual a ", "≤": " menor ou igual a ", "…": "...",
        "☐": "", "☑": "", "·": ","}
# o que sobra no roteiro e ninguém lê em voz alta: reprova até ganhar uma troca
RESIDUO = [
    (r"(?i)\b(abaixo|a seguir)\b|\bacima\b(?! de)", "aponta para a página"),
    (r"\S*[\\/{}|<>=$*_#]\S*", "caminho, comando ou símbolo"),
    (r"(?<!\w)--?[a-zA-Z][\w-]*", "flag de linha de comando"),
    (r"\S+\.(sh|md|json|ya?ml|txt|py|mjs|cs|env|snap|mdc)\b", "nome de arquivo"),
    (r"\w\(\S*\)", "parênteses colados a código"),
    (r"\[[^\]]*\]", "colchetes"),
    (r"(?i)\bseção \d", "seção por número: o ouvinte não tem como achar (use `secoes` no audio/NN.yaml)"),
    (r"(?<![\d.])v?\d+\.\d+\.\d+\b", "número de versão de três partes"),
    (r"^:::+$|!\[|\[,|\]\{", "resto de marcação"),
    (r"\.,|\?\.", "pontuação dobrada"),
    (r"(?i)\b(tabela|coluna|painel|painéis)\b|esquerda para a direita", "palavra de página impressa"),
    (r"\.\.\.|\"\w+\": ", "resto de extração"),
    (r"[()]", "parêntese"),
]


def blocos(md):
    """Parte o capítulo em blocos: ('painel'|'caixa'|'tabela'|'figura'|'titulo'|'texto', conteúdo, classe)."""
    linhas, i, out = md.split("\n"), 0, []
    while i < len(linhas):
        l = linhas[i]
        m = re.match(r"^:::+\s*\{([^}]*)\}", l)
        if m:
            cls = re.findall(r"\.([\w-]+)", m.group(1))
            j = i + 1
            while j < len(linhas) and not re.match(r"^:::+\s*$", linhas[j]):
                j += 1
            corpo = "\n".join(linhas[i + 1:j])
            tipo = "painel" if any(c in PAINEL for c in cls) else "caixa"
            out.append((tipo, corpo, cls[0] if cls else ""))
            i = j + 1
        elif l.startswith("|"):
            j = i
            while j < len(linhas) and linhas[j].startswith("|"):
                j += 1
            out.append(("tabela", "\n".join(linhas[i:j]), ""))
            i = j
        elif l.startswith("!["):
            out.append(("figura", l, ""))
            i += 1
        elif l.startswith("#"):
            out.append(("titulo", l, ""))
            i += 1
        elif not l.strip():
            i += 1
        else:
            j = i + 1   # a linha i entra sempre: cerca fora do padrão não pode prender o laço
            while j < len(linhas) and linhas[j].strip() and not re.match(r"^(:::|\||!\[|#)", linhas[j]):
                # item de lista começa parágrafo novo
                if re.match(r"^\s*(\d+\.|-)\s", linhas[j]):
                    break
                j += 1
            out.append(("texto", " ".join(x.strip() for x in linhas[i:j]), ""))
            i = j
    return out


def limpa(t):
    t = re.sub(r"\s*\[[^\]\[]*?,\s*\d{4}[a-z]?\]", "", t)          # citação [Chave, ano]
    t = re.sub(r"^\s*-\s*\[[ xX]\]\s*", "", t)                 # item de checklist
    t = re.sub(r"^\s*-\s+", "", t)
    m = re.match(r"^\s*(\d+)\.\s+(.*)$", t)
    if m and int(m.group(1)) < len(NUM):
        t = f"Passo {NUM[int(m.group(1))]}. {m.group(2)}"
    t = re.sub(r"\]\{\.[\w-]+\}", "", t).replace("[**", "**")
    t = re.sub(r"\*\*|(?<!\w)\*|\*(?!\w)|`", "", t)
    for a, b in {**CIRC, **SIMB}.items():
        t = t.replace(a, b)
    t = re.sub(r"(\d) ?%", r"\1 por cento", t)
    t = re.sub(r"\b(\d{1,2})/(\d{2})/(\d{4})\b", lambda m: f"{int(m.group(1))} de {MES[int(m.group(2)) - 1]} de {m.group(3)}", t)
    t = re.sub(r"\b(\d{1,2})/(\d{2})\b", lambda m: f"{int(m.group(1))} de {MES[int(m.group(2)) - 1]}", t)
    t = t.replace(" — ", ", ").replace("—", ", ").replace(" vs ", " versus ")
    t = re.sub(r"\s+", " ", t).replace(" ,", ",")
    return re.sub(r",\s*,", ",", t).strip()


def sem_parenteses(t):
    """Parêntese não se fala: vira aposto entre vírgulas. O que ficar ruim assim ganha troca no audio/NN.yaml."""
    t = re.sub(r"\s*\(([^()]*)\)(?=[,.;:!?])", r", \1", t)
    t = re.sub(r"\s*\(([^()]*)\)", r", \1,", t)
    return re.sub(r",\s*,", ",", t)


FECHO = {"caso-real": "Fim do caso real.", "tech": "Fim do aparte técnico.", "honesto": "Fim da nota de honestidade."}
ORD = ["", "um", "dois", "três", "quatro", "cinco", "seis", "sete", "oito", "nove", "dez"]


def titulo(l):
    nivel, txt = re.match(r"^(#+)\s*(.*)$", l).groups()
    if txt.rstrip().endswith("?"):
        return limpa(re.sub(r"^\d+(\.\d+)*\.?\s+", "", txt))
    if len(nivel) == 1:
        m = re.match(r"^(\d+)\s*—\s*(.*)$", txt)
        return f"Capítulo {m.group(1)}. {limpa(m.group(2))}." if m else limpa(txt) + "."
    return limpa(re.sub(r"^\d+(\.\d+)*\.?\s+", "", txt)) + "."


def identidade(tipo, corpo):
    """O texto em que a `chave` do audio/NN.yaml é procurada: título do painel ou cabeçalho da tabela."""
    if tipo == "painel":
        return next((x for x in corpo.split("\n") if x.strip()), "")
    return corpo.split("\n")[0]


TODOS = ["00"] + [f"{i:02d}" for i in range(1, 17)] + ["80"]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    so_lista = "--pendencias" in sys.argv
    if "--todos" in sys.argv:   # prefácio, capítulos 01 a 16 e sobre o autor; apêndices não entram no áudio
        import subprocess
        ruim = [n for n in TODOS if subprocess.run([sys.executable, __file__, n]).returncode]
        sys.exit(f"roteiro-audio: reprovado em {', '.join(ruim)}" if ruim else 0)
    if not args:
        sys.exit(__doc__)
    n = args[0]
    fontes = glob.glob(f"build/md/{n}-*.md")
    if len(fontes) != 1:
        sys.exit(f"roteiro-audio: esperava um build/md/{n}-*.md (rode make inject), achei {len(fontes)}")
    md = open(fontes[0], encoding="utf-8").read()
    arq = f"audio/{n}.yaml"
    cfg = yaml.safe_load(open(arq, encoding="utf-8")) if os.path.exists(arq) else {}
    falas = list(cfg.get("falas") or [])
    trocas = list(cfg.get("trocas") or [])
    secoes = cfg.get("secoes") or {}
    aceitos = {str(x).lower() for x in (cfg.get("aceitos") or [])}
    paragrafos = list(cfg.get("paragrafos") or [])
    erros, saida, usados, item = [], [], 0, 0

    for tipo, corpo, cls in blocos(md):
        if tipo in ("painel", "tabela"):
            ident = identidade(tipo, corpo)
            f = falas[usados] if usados < len(falas) else None
            if f is None:
                erros.append(f"{tipo} sem fala: {ident[:90]}")
                continue
            usados += 1
            if f.get("chave", "\0") not in ident:
                erros.append(f"fala {usados}: a chave {f.get('chave')!r} não está em: {ident[:90]}")
                continue
            if f.get("fala"):
                saida.extend(p.strip() for p in f["fala"].strip().split("\n\n"))
        elif tipo == "figura":
            leg = re.match(r"^!\[(.*)\]\([^)]*\)", corpo).group(1)
            saida.append(limpa("Aqui o livro traz uma figura. " + leg))
        elif tipo == "titulo":
            saida.append(titulo(corpo))
        elif tipo == "caixa":
            for p in re.split(r"\n\s*\n", corpo):
                if p.strip():
                    saida.append(limpa(" ".join(x.strip() for x in p.split("\n"))))
            if cls in FECHO:   # o ouvinte não vê a borda da caixa: precisa ouvir onde ela acaba
                lab = cls == "caso-real" and "Caso de laboratório" in corpo[:60]
                saida.append("Fim do caso de laboratório." if lab else FECHO[cls])
        elif re.match(r"^\s*-\s*\[[ xX]\]", corpo):
            item += 1
            saida.append(f"Item {ORD[item]}. " + limpa(corpo))
        else:
            if item:
                saida.append("Fim do checklist.")
                item = 0
            saida.append(limpa(corpo))
    if item:
        saida.append("Fim do checklist.")
    if usados < len(falas):
        erros.append(f"{len(falas) - usados} fala(s) sobrando no {arq}: o capítulo perdeu painel ou tabela")

    # parágrafo inteiro refeito para o ouvido: acha pelo começo, que tem de casar com um parágrafo só
    for i, g in enumerate(paragrafos, 1):
        alvo = [k for k, s in enumerate(saida) if s.startswith(g["comeca"])]
        if len(alvo) != 1:
            erros.append(f"parágrafo {i}: {g['comeca'][:60]!r} começa {len(alvo)} parágrafo(s); tem de ser 1")
        else:
            saida[alvo[0]] = " ".join(g["para"].split())
    texto = "\n\n".join(s for s in saida if s)
    for i, t in enumerate(trocas, 1):
        c = texto.count(t["de"])
        if c != 1 and not (t.get("todas") and c > 1):
            erros.append(f"troca {i}: {t['de'][:70]!r} aparece {c} vez(es) no roteiro; tem de ser 1")
        else:
            texto = texto.replace(t["de"], t.get("para") or "")
    for num, nome in secoes.items():
        texto = re.sub(rf"(?i)\bseção {num}\b", f"parte sobre {nome}", texto)
    pron = yaml.safe_load(open("audio/pronuncia.yaml", encoding="utf-8")) if os.path.exists("audio/pronuncia.yaml") else []
    for t in sorted(pron or [], key=lambda x: -len(x["de"])):
        texto = texto.replace(t["de"], t["para"])
    texto = "\n\n".join(sem_parenteses(par) for par in texto.split("\n\n") if par.strip())
    texto = re.sub(r"[ \t]+", " ", texto)

    pend = []
    for par in texto.split("\n\n"):
        asp = [m.start() for m in re.finditer('"', par)]   # aspas em pares: citação literal longa não se ouve
        for a, f in zip(asp[0::2], asp[1::2]):
            if f - a > 110:
                pend.append(f"citação literal longa (o ouvinte não ouve onde começa e acaba): …{par[a:a + 70]}…")
        for rx, motivo in RESIDUO:
            for m in re.finditer(rx, par):
                if m.group(0).lower() in aceitos:   # palavra que o capítulo usa de propósito (audio/NN.yaml › aceitos)
                    continue
                ini = max(0, m.start() - 45)
                pend.append(f"{motivo}: …{par[ini:m.end() + 25]}…")
    pend = list(dict.fromkeys(pend))

    os.makedirs("build/audio", exist_ok=True)
    dest = "build/audio/" + os.path.basename(fontes[0])[:-3] + ".txt"
    open(dest, "w", encoding="utf-8").write(texto + "\n")
    pal = len(texto.split())
    print(f"roteiro-audio: {dest} — {pal} palavras, ≈ {round(pal / 150)} min a 150 palavras por minuto; "
          f"{usados} fala(s) de painel e tabela, {len(trocas)} troca(s)")
    for e in erros:
        print("  ERRO", e)
    for p in pend:
        print("  FALTA TROCA", p)
    print(f"roteiro-audio: {len(erros)} erro(s), {len(pend)} trecho(s) que não se leem em voz alta")
    if (erros or pend) and not so_lista:
        sys.exit(1)


if __name__ == "__main__":
    main()
