#!/usr/bin/env python3
"""Gera pacotes/inss.json a partir de basicos.py e especificos.py.

Uso: python3 fontes/inss/gerar.py
Os ids das questões são formados por matéria + assunto + posição. Para não perder
o progresso dos alunos, acrescente questões novas sempre no fim da lista do assunto
e não renomeie matérias nem assuntos já publicados.
"""
import json, os, re, sys, unicodedata, datetime

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import basicos, especificos  # noqa: E402

VERSAO = 1

def slug(t, n):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:n].strip("-")

materias = []
for nome_m, assuntos in basicos.MATERIAS + especificos.MATERIAS:
    lista = []
    for nome_a, texto, questoes in assuntos:
        qs = []
        for i, (enunciado, certo, explicacao) in enumerate(questoes, 1):
            qs.append({
                "id": f"inss-{slug(nome_m, 14)}-{slug(nome_a, 24)}-{i:02d}",
                "e": enunciado, "o": ["Certo", "Errado"], "c": 0 if certo else 1, "x": explicacao,
            })
        lista.append({"nome": nome_a, "texto": texto, "questoes": qs})
    materias.append({"nome": nome_m, "assuntos": lista})

pacote = {
    "id": "inss",
    "nome": "INSS — Técnico do Seguro Social",
    "banca": "Cebraspe",
    "descricao": "Baseado no edital do último concurso (Edital nº 1/2022). Questões no formato Certo ou Errado, como na prova da Cebraspe.",
    "versao": VERSAO,
    "atualizado": datetime.date.today().isoformat(),
    "fonte": "Conteúdo programático do Edital nº 1 – INSS, de 12/9/2022 (Técnico do Seguro Social)",
    "materias": materias,
}
destino = os.path.join(AQUI, "..", "..", "pacotes", "inss.json")
with open(destino, "w", encoding="utf-8") as f:
    json.dump(pacote, f, ensure_ascii=False, indent=1)
n = sum(len(a["questoes"]) for m in materias for a in m["assuntos"])
print(f"pacotes/inss.json: {len(materias)} matérias, {sum(len(m['assuntos']) for m in materias)} assuntos, {n} questões")
