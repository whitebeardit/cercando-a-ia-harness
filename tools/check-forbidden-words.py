#!/usr/bin/env python3
import re, sys, pathlib
WORDS = ["nos dias de hoje","cada vez mais","é importante destacar","nesse contexto","com foco em resultados","soluções inovadoras","transformação digital","gerar valor",
         "isso vai mudar tudo","ninguém está falando disso","o segredo","você está fazendo tudo errado","a ia vai substituir","revolucionário","disruptivo","potencialize","jornada","o futuro chegou","```mermaid",
         # 27/09/2026 (AD-055): famílias do no-ai-slop (skill de Peter Yang, MIT — vault › dicas-de-ia/no-ai-slop)
         # que o livro ainda não tinha. As 41 expressões abaixo mediam ZERO em book/ no dia em que entraram:
         # é catraca contra regressão nos quinze capítulos que faltam revisar, não conserto de texto existente.
         # falsa revelação ("faux-insight setups")
         "o que ninguém conta","o que ninguém te diz","a maioria erra","poucos percebem","o que quase ninguém",
         # elogio inflado ("importance puffery")
         "é um marco","papel fundamental","papel vital","reforça a importância","consolida sua posição","de suma importância",
         # atribuição vaga ("weasel attribution") — a política de evidência já exige fonte e data
         "especialistas concordam","estudos mostram","muitos argumentam","é sabido que","todo mundo sabe que",
         # verbo fraco perifrástico ("fake-strong verbs")
         "tem a capacidade de","faz uso de","atua como",
         # fecho de recapitulação ("summary-recap endings") — o leitor acabou de ler
         "em conclusão","em última análise","no fim das contas","no final das contas","em suma","resumindo",
         # pigarro de abertura ("throat-clearing openers")
         "sejamos claros","a verdade é que","a realidade é que","vamos ao ponto","para ser honesto",
         # vocabulário de polimento ("words to cut")
         "alavancar","empoderar","divisor de águas","mudança de paradigma","em constante evolução","multifacetado","meticuloso",
         "vale a pena notar","é importante notar","vale ressaltar","vamos mergulhar"]
errs = 0
for f in sys.argv[1:]:
    t = pathlib.Path(f).read_text(encoding="utf-8").lower()
    for w in WORDS:
        for m in re.finditer(re.escape(w), t): print(f"{f}:{t[:m.start()].count(chr(10))+1}: proibido: {w}"); errs += 1
print(f"check-forbidden-words: {errs} erro(s)"); sys.exit(1 if errs else 0)
