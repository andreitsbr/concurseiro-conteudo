# Dados do pacote INSS. Aumente VERSAO a cada publicação com mudanças.
ID = "inss"
NOME = "INSS 2022 — Técnico do Seguro Social"
BANCA = "Cebraspe"
DESCRICAO = "Baseado no edital do último concurso (Edital nº 1/2022). Questões no formato Certo ou Errado, como na prova da Cebraspe."
VERSAO = 5
FONTE = "Conteúdo programático do Edital nº 1 – INSS, de 12/9/2022 (Técnico do Seguro Social)"
DICAS = "dicas"   # dicas para decorar (fontes/<id>/dicas.py)
MODULOS = ["basicos", "especificos"]
LEIS = "leis"   # lei seca grifada (fontes/inss/leis.py)

# Peso de cada matéria na prova, em itens. O edital fixa 50 itens de conhecimentos básicos e
# 70 de específicos, sem dividir por matéria; aqui cada bloco foi repartido por igual.
PESOS = {
    "Língua Portuguesa": 9, "Ética no Serviço Público": 8, "Noções de Direito Constitucional": 8,
    "Noções de Direito Administrativo": 9, "Noções de Informática": 8, "Raciocínio Lógico-Matemático": 8,
    "Seguridade Social": 14, "Segurados e Contribuintes do RGPS": 14, "Custeio da Seguridade Social": 14,
    "Benefícios do RGPS": 14, "Assistência Social e Regimes Especiais": 14,
}
PESOS_NOTA = "O edital de 2022 prevê 50 itens de conhecimentos básicos e 70 de específicos, sem dividir por matéria. O peso de cada matéria é uma estimativa: cada bloco foi repartido por igual."

# Estrutura da prova objetiva e nota de corte (usadas no Termômetro da Aprovação e na Prova real).
PROVA = {
    "itens": 120, "minutos": 210, "liquida": True,
    "blocos": [
        {"nome": "Conhecimentos básicos", "itens": 50, "minimo": 10,
         "materias": ["Língua Portuguesa", "Ética no Serviço Público", "Noções de Direito Constitucional",
                      "Noções de Direito Administrativo", "Noções de Informática", "Raciocínio Lógico-Matemático"]},
        {"nome": "Conhecimentos específicos", "itens": 70, "minimo": 21,
         "materias": ["Seguridade Social", "Segurados e Contribuintes do RGPS", "Custeio da Seguridade Social",
                      "Benefícios do RGPS", "Assistência Social e Regimes Especiais"]},
    ],
    "minimo_total": 36,
    "corte": 98,
    "corte_nota": ("Referência: o 996º colocado nacional do INSS 2022 fez 98 pontos líquidos de 120 (levantamento do Gran Cursos); "
                   "o corte real variou por gerência executiva. Mínimos do edital: 10 em básicos, 21 em específicos e 36 no total."),
}
