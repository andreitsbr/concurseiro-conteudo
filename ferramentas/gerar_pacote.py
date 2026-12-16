#!/usr/bin/env python3
"""Gera pacotes/<id>.json a partir de uma pasta de fontes.

Uso: python3 ferramentas/gerar_pacote.py fontes/<id>

A pasta precisa ter:
  meta.py  -> ID, NOME, BANCA, DESCRICAO, VERSAO, FONTE e MODULOS (lista de módulos com MATERIAS)
  <módulo>.py para cada item de MODULOS, com a lista MATERIAS:
      MATERIAS = [
        ("Nome da matéria", [
          ("Nome do assunto", ["parágrafo do texto de estudo", ...], [
              ("Afirmação", True, "Explicação"),                       # Certo ou Errado
              ("Enunciado", ["A", "B", "C", "D", "E"], 2, "Explicação"), # múltipla escolha (índice da correta, começando em 0)
          ]),
        ]),
      ]

Os ids das questões são formados por prefixo + matéria + assunto + posição. Para não
apagar o progresso dos alunos: nunca renomeie matérias ou assuntos já publicados e
acrescente questões novas sempre no FIM da lista do assunto.
"""
import datetime, importlib, json, os, re, sys, unicodedata

def slug(t, n):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:n].strip("-")

def questao(qid, item):
    if len(item) == 3:
        enunciado, certo, explicacao = item
        if not isinstance(certo, bool):
            raise ValueError(f"{qid}: em questão de Certo ou Errado, o 2º campo deve ser True ou False")
        return {"id": qid, "e": enunciado, "o": ["Certo", "Errado"], "c": 0 if certo else 1, "x": explicacao}
    if len(item) == 4:
        enunciado, alternativas, correta, explicacao = item
        return {"id": qid, "e": enunciado, "o": list(alternativas), "c": correta, "x": explicacao}
    raise ValueError(f"{qid}: questão deve ter 3 campos (Certo/Errado) ou 4 (múltipla escolha)")

def gerar(pasta):
    pasta = os.path.abspath(pasta)
    sys.path.insert(0, pasta)
    meta = importlib.import_module("meta")
    prefixo = getattr(meta, "PREFIXO", meta.ID)
    materias = []
    for nome_mod in meta.MODULOS:
        for nome_m, assuntos in importlib.import_module(nome_mod).MATERIAS:
            lista = []
            for nome_a, texto, questoes in assuntos:
                base = f"{prefixo}-{slug(nome_m, 14)}-{slug(nome_a, 24)}"
                qs = [questao(f"{base}-{i:02d}", item) for i, item in enumerate(questoes, 1)]
                lista.append({"nome": nome_a, "texto": texto, "questoes": qs})
            materias.append({"nome": nome_m, "assuntos": lista})
    pacote = {
        "id": meta.ID, "nome": meta.NOME, "banca": meta.BANCA, "descricao": meta.DESCRICAO,
        "versao": meta.VERSAO, "atualizado": datetime.date.today().isoformat(),
        "fonte": meta.FONTE, "materias": materias,
    }
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    destino = os.path.join(raiz, "pacotes", meta.ID + ".json")
    with open(destino, "w", encoding="utf-8") as f:
        json.dump(pacote, f, ensure_ascii=False, indent=1)
    n = sum(len(a["questoes"]) for m in materias for a in m["assuntos"])
    print(f"pacotes/{meta.ID}.json: versão {meta.VERSAO}, {len(materias)} matérias, "
          f"{sum(len(m['assuntos']) for m in materias)} assuntos, {n} questões")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    gerar(sys.argv[1])
