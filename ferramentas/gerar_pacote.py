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

Opcional em meta.py:
  PESOS = {"Nome da matéria": itens na prova, ...}  -> o ciclo de estudos do app divide o tempo por esse peso
  PESOS_NOTA = "de onde veio o peso"                  -> aparece para o aluno
  LEIS = "leis"                                       -> módulo com a lei seca grifada (lista LEIS):
      LEIS = [
        ("Lei nº 8.213/1991 · Benefícios", "url do Planalto", [
          ("Art. 15", "alta", "nota curta", ["linha do texto com [[trecho grifado]]", ...], [questões]),
        ]),
      ]
      importância: "alta" (cai muito), "media" (cai às vezes) ou "baixa" (leitura de apoio)

Termômetro e Prova real, opcional em meta.py:
  PROVA = {"itens": 120, "minutos": 210, "liquida": True (Cebraspe: erro anula acerto),
           "blocos": [{"nome": ..., "itens": 50, "minimo": 10, "materias": [...]}], "minimo_total": 36,
           "corte": 98, "corte_nota": "de onde veio a nota de corte"}

Bilíngue (prova em inglês), com IDIOMAS = ["en", "pt"] em meta.py:
  texto do assunto: [("parágrafo em inglês", "parágrafo em português"), ...]
  questão: (("enunciado EN", "enunciado PT"), [("A EN", "A PT"), ("B EN", "B PT"), ...], índice_correta, ("explicação EN", "explicação PT"))
  O app mostra inglês, português ou os dois, conforme o aluno escolher.

Os ids das questões são formados por prefixo + matéria + assunto + posição. Para não
apagar o progresso dos alunos: nunca renomeie matérias ou assuntos já publicados e
acrescente questões novas sempre no FIM da lista do assunto.
"""
import datetime, importlib, json, os, re, sys, unicodedata

def slug(t, n):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:n].strip("-")

def _bi(v, onde):
    """Separa um texto bilíngue (inglês, português) em (pt, en). Texto simples volta como (texto, None)."""
    if isinstance(v, tuple):
        if len(v) != 2 or not all(isinstance(x, str) and x.strip() for x in v):
            raise ValueError(f"{onde}: texto bilíngue deve ser (\"inglês\", \"português\")")
        return v[1], v[0]
    return v, None

def questao(qid, item):
    if len(item) == 4 and isinstance(item[0], tuple):
        # Bilíngue: (("EN", "PT"), [("A en", "A pt"), ...], correta, ("expl EN", "expl PT"))
        e_pt, e_en = _bi(item[0], qid)
        alts = [_bi(a, qid) for a in item[1]]
        x_pt, x_en = _bi(item[3], qid)
        return {"id": qid, "e": e_pt, "o": [a[0] for a in alts], "c": item[2], "x": x_pt,
                "e_en": e_en, "o_en": [a[1] for a in alts], "x_en": x_en}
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
                pares = [_bi(t, nome_a) for t in texto]
                ass = {"nome": nome_a, "texto": [p[0] for p in pares], "questoes": qs}
                if any(p[1] for p in pares):
                    ass["texto_en"] = [p[1] or p[0] for p in pares]
                lista.append(ass)
            materias.append({"nome": nome_m, "assuntos": lista})
    # Dicas para decorar (mnemônicos), opcionais: DICAS = "dicas" em meta.py e
    # fontes/<id>/dicas.py com DICAS = {("Matéria", "Assunto"): "dica" ou ("dica EN", "dica PT")}
    if getattr(meta, "DICAS", None):
        dicas = importlib.import_module(meta.DICAS).DICAS
        por_nome = {(m["nome"], a["nome"]): a for m in materias for a in m["assuntos"]}
        for chave, dica in dicas.items():
            if chave not in por_nome:
                raise ValueError(f"DICAS: assunto inexistente {chave}")
            pt, en = _bi(dica, str(chave))
            por_nome[chave]["dica"] = pt
            if en:
                por_nome[chave]["dica_en"] = en
    # Como cai na prova e pegadinhas escritas à mão, opcionais: PROVA_DICAS = "provadicas" em meta.py e
    # fontes/<id>/provadicas.py com CAI = {("Matéria", "Assunto"): "texto"} e
    # PEG = {("Matéria", "Assunto"): ["pegadinha 1", "pegadinha 2"]} (em curso bilíngue, cada texto é um par).
    # Sem eles, o app monta os dois cartões sozinho a partir das questões.
    if getattr(meta, "PROVA_DICAS", None):
        mod = importlib.import_module(meta.PROVA_DICAS)
        por_nome = {(m["nome"], a["nome"]): a for m in materias for a in m["assuntos"]}
        for chave, txt in getattr(mod, "CAI", {}).items():
            if chave not in por_nome:
                raise ValueError(f"CAI: assunto inexistente {chave}")
            pt, en = _bi(txt, str(chave))
            por_nome[chave]["cai"] = pt
            if en:
                por_nome[chave]["cai_en"] = en
        for chave, itens in getattr(mod, "PEG", {}).items():
            if chave not in por_nome:
                raise ValueError(f"PEG: assunto inexistente {chave}")
            pares = [_bi(t, str(chave)) for t in itens]
            por_nome[chave]["peg"] = [x[0] for x in pares]
            if any(x[1] for x in pares):
                por_nome[chave]["peg_en"] = [x[1] or x[0] for x in pares]
    leis = []
    if getattr(meta, "LEIS", None):
        for nome_l, url, artigos in importlib.import_module(meta.LEIS).LEIS:
            arts = []
            for ref, imp, nota, texto, questoes in artigos:
                if imp not in ("alta", "media", "baixa"):
                    raise ValueError(f"{nome_l} {ref}: importância deve ser alta, media ou baixa")
                base = f"{prefixo}-lei-{slug(nome_l, 14)}-{slug(ref, 24)}"
                qs = [questao(f"{base}-{i:02d}", item) for i, item in enumerate(questoes, 1)]
                arts.append({"ref": ref, "imp": imp, "nota": nota, "texto": texto, "questoes": qs})
            leis.append({"nome": nome_l, "fonte": url, "artigos": arts})
    pacote = {
        "id": meta.ID, "nome": meta.NOME, "banca": meta.BANCA, "descricao": meta.DESCRICAO,
        "versao": meta.VERSAO, "atualizado": datetime.date.today().isoformat(),
        "fonte": meta.FONTE, "materias": materias,
    }
    if getattr(meta, "PESOS", None):
        nomes = [m["nome"] for m in materias]
        for k in meta.PESOS:
            if k not in nomes:
                raise ValueError(f"PESOS: a matéria '{k}' não existe no pacote")
        pacote["pesos"] = meta.PESOS
        pacote["pesos_nota"] = getattr(meta, "PESOS_NOTA", "")
    if leis:
        pacote["leis"] = leis
    if getattr(meta, "PROVA", None):
        pv = meta.PROVA
        nomes = [m["nome"] for m in materias]
        for b in pv.get("blocos", []):
            for m in b["materias"]:
                if m not in nomes:
                    raise ValueError(f"PROVA: matéria '{m}' não existe no pacote")
        pacote["prova"] = pv
    if getattr(meta, "IDIOMAS", None):
        pacote["idiomas"] = meta.IDIOMAS
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    destino = os.path.join(raiz, "pacotes", meta.ID + ".json")
    with open(destino, "w", encoding="utf-8") as f:
        json.dump(pacote, f, ensure_ascii=False, indent=1)
    n = sum(len(a["questoes"]) for m in materias for a in m["assuntos"])
    print(f"pacotes/{meta.ID}.json: versão {meta.VERSAO}, {len(materias)} matérias, "
          f"{sum(len(m['assuntos']) for m in materias)} assuntos, {n} questões"
          + (f", lei seca: {sum(len(l['artigos']) for l in leis)} artigos e "
             f"{sum(len(a['questoes']) for l in leis for a in l['artigos'])} questões" if leis else ""))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    gerar(sys.argv[1])
