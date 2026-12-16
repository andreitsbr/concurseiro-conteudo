#!/usr/bin/env python3
"""Lê o texto VIGENTE de artigos de leis federais a partir das capturas do Planalto
publicadas no repositório público Licitei/leis (markdown com o texto revogado ~~riscado~~).

Uso: python3 ferramentas/leis.py <arquivo.md> <artigo> [<artigo> ...]
Ex.: python3 ferramentas/leis.py /tmp/leis/lei-1991-07-24-8213.md 15 16 25
"""
import re, sys

NOTA = re.compile(r"\s*\[\((?:Redação|Incluíd|Incluid|Vide|Vigência|Revogad|Renumerad|Regulamento|Promulga|Produção)[^\]]*\)\]\([^)]*\)")
LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")

def limpar(linha):
    linha = NOTA.sub("", linha)
    linha = LINK.sub(r"\1", linha)
    linha = re.sub(r"\s*\((?:Redação dada|Incluído|Incluída|Vide|Vigência)[^)]*\)", "", linha)
    return re.sub(r"\s+", " ", linha).strip()

def artigo(md, num):
    linhas = md.split("\n")
    ini = re.compile(r"^(?:\*\*)?Art\.\s*" + re.escape(num) + r"(?:º|o|°)?(?:\s*[\.\-–]|\s)")
    prox = re.compile(r"^(?:\*\*)?Art\.\s*\d+")
    saida, dentro = [], False
    for l in linhas:
        s = l.strip()
        if not dentro:
            if ini.match(s) and not s.startswith("~~"):
                dentro = True
            elif ini.match(s.lstrip("~")) and s.startswith("~~"):
                continue
            else:
                continue
        elif prox.match(s.lstrip("~*")) and not ini.match(s.lstrip("~*")):
            break
        if not s or s.startswith("~~") or s.startswith("#") or re.match(r"^(Seção|Subseção|CAPÍTULO|Capítulo|TÍTULO|Título|Das? |Dos? )", s):
            continue
        saida.append(limpar(s))
    return [x for x in saida if x]

if __name__ == "__main__":
    md = open(sys.argv[1], encoding="utf-8").read()
    for n in sys.argv[2:]:
        print("\n".join(artigo(md, n))); print("-" * 40)
