#!/usr/bin/env python3
"""Valida um pacote de concurso antes de publicar.

Uso: python3 ferramentas/validar.py pacotes/inss.json
"""
import re
import json, sys, collections

def validar(caminho):
    erros, avisos = [], []
    with open(caminho, encoding="utf-8") as f:
        pk = json.load(f)
    for campo in ("id", "nome", "versao", "materias"):
        if campo not in pk:
            erros.append(f"falta o campo '{campo}'")
    if erros:
        return erros, avisos, {}
    ids, letras, total, n_assuntos = set(), collections.Counter(), 0, 0
    for m in pk["materias"]:
        if not m.get("nome") or not isinstance(m.get("assuntos"), list):
            erros.append(f"matéria inválida: {m.get('nome')}")
            continue
        for a in m["assuntos"]:
            n_assuntos += 1
            onde = f"{m['nome']} > {a.get('nome')}"
            if not a.get("nome"):
                erros.append(f"assunto sem nome em {m['nome']}")
            texto = a.get("texto", [])
            if not texto:
                avisos.append(f"{onde}: sem texto de estudo")
            if len(a.get("questoes", [])) < 3:
                avisos.append(f"{onde}: menos de 3 questões")
            for q in a.get("questoes", []):
                total += 1
                qid = q.get("id")
                if not qid or qid in ids:
                    erros.append(f"{onde}: id ausente ou repetido ({qid})")
                ids.add(qid)
                o = q.get("o", [])
                if not q.get("e") or not isinstance(o, list) or not 2 <= len(o) <= 5:
                    erros.append(f"{qid}: enunciado ou alternativas inválidos")
                    continue
                if not isinstance(q.get("c"), int) or not 0 <= q["c"] < len(o):
                    erros.append(f"{qid}: índice da resposta correta inválido")
                if len(set(o)) != len(o):
                    erros.append(f"{qid}: alternativas repetidas")
                if not q.get("x"):
                    avisos.append(f"{qid}: sem explicação")
                if "e_en" in q:
                    oe = q.get("o_en", [])
                    if not q["e_en"] or len(oe) != len(o) or not q.get("x_en"):
                        erros.append(f"{qid}: versão em inglês incompleta")
                    if len(set(oe)) != len(oe):
                        erros.append(f"{qid}: alternativas repetidas em inglês")
                if len(o) >= 4:
                    letras["ABCDE"[q["c"]]] += 1
    if not re.search(r"\b(19|20)\d\d\b", pk.get("nome", "")):
        erros.append("o nome do concurso precisa ter o ano do edital ou da prova, ex.: \"INSS 2022 — Técnico do Seguro Social\"")
    n_leis = 0
    for lei in pk.get("leis", []):
        if not lei.get("nome") or not isinstance(lei.get("artigos"), list):
            erros.append(f"lei inválida: {lei.get('nome')}")
            continue
        for art in lei["artigos"]:
            onde = f"{lei['nome']} > {art.get('ref')}"
            if art.get("imp") not in ("alta", "media", "baixa"):
                erros.append(f"{onde}: importância inválida")
            texto = art.get("texto") or []
            if not texto:
                erros.append(f"{onde}: sem texto da lei")
            for linha in texto:
                if linha.count("[[") != linha.count("]]"):
                    erros.append(f"{onde}: grifo [[ ]] aberto e não fechado")
            if len(art.get("questoes", [])) < 2:
                avisos.append(f"{onde}: menos de 2 questões de literalidade")
            for q in art.get("questoes", []):
                n_leis += 1
                qid = q.get("id")
                if not qid or qid in ids:
                    erros.append(f"{onde}: id ausente ou repetido ({qid})")
                ids.add(qid)
                o = q.get("o", [])
                if not q.get("e") or not isinstance(o, list) or not 2 <= len(o) <= 5 or not isinstance(q.get("c"), int) or not 0 <= q["c"] < len(o):
                    erros.append(f"{qid}: questão inválida")
    nomes = [m.get("nome") for m in pk["materias"]]
    for k, v in (pk.get("pesos") or {}).items():
        if k not in nomes:
            erros.append(f"pesos: matéria inexistente '{k}'")
        if not isinstance(v, (int, float)) or v <= 0:
            erros.append(f"pesos: valor inválido para '{k}'")
    if total and letras:
        maior = max(letras.values()) / sum(letras.values())
        if maior > 0.35:
            avisos.append(f"gabarito concentrado numa letra ({dict(letras)}); o app embaralha, mas vale equilibrar")
    return erros, avisos, {"questoes": total, "assuntos": n_assuntos, "materias": len(pk["materias"]), "questoes_lei_seca": n_leis}

if __name__ == "__main__":
    ok = True
    for caminho in sys.argv[1:]:
        erros, avisos, resumo = validar(caminho)
        print(f"== {caminho}: {resumo}")
        for e in erros: print("  ERRO:", e)
        for a in avisos[:30]: print("  aviso:", a)
        if len(avisos) > 30: print(f"  ... mais {len(avisos) - 30} avisos")
        ok = ok and not erros
    sys.exit(0 if ok else 1)
