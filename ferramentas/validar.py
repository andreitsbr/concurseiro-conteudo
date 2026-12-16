#!/usr/bin/env python3
"""Valida um pacote de concurso antes de publicar.

Uso: python3 ferramentas/validar.py pacotes/inss.json
"""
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
                if len(o) == 5:
                    letras["ABCDE"[q["c"]]] += 1
    if total and letras:
        maior = max(letras.values()) / sum(letras.values())
        if maior > 0.35:
            avisos.append(f"gabarito concentrado numa letra ({dict(letras)}); o app embaralha, mas vale equilibrar")
    return erros, avisos, {"questoes": total, "assuntos": n_assuntos, "materias": len(pk["materias"])}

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
