#!/usr/bin/env python3
"""Gera indice.json a partir dos pacotes em pacotes/*.json.

Uso: python3 ferramentas/gerar_indice.py
"""
import json, glob, os, datetime

raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pacotes = []
for caminho in sorted(glob.glob(os.path.join(raiz, "pacotes", "*.json"))):
    with open(caminho, encoding="utf-8") as f:
        pk = json.load(f)
    n = sum(len(a["questoes"]) for m in pk["materias"] for a in m["assuntos"])
    pacotes.append({
        "id": pk["id"],
        "nome": pk["nome"],
        "banca": pk.get("banca", ""),
        "descricao": pk.get("descricao", ""),
        "versao": pk["versao"],
        "atualizado": pk.get("atualizado", ""),
        "questoes": n,
        "assuntos": sum(len(m["assuntos"]) for m in pk["materias"]),
        "questoes_lei_seca": sum(len(a["questoes"]) for l in pk.get("leis", []) for a in l["artigos"]),
        "arquivo": "pacotes/" + os.path.basename(caminho),
        "tamanho_kb": round(os.path.getsize(caminho) / 1024),
    })
indice = {"atualizado": datetime.date.today().isoformat(), "pacotes": pacotes}
with open(os.path.join(raiz, "indice.json"), "w", encoding="utf-8") as f:
    json.dump(indice, f, ensure_ascii=False, indent=2)
print(f"indice.json com {len(pacotes)} pacote(s)")
