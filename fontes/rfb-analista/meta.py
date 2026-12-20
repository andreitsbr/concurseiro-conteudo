# Dados do pacote Receita Federal 2026 — Analista-Tributário. Aumente VERSAO a cada publicação com mudanças.
ID = "rfb-analista"
NOME = "RFB 2026 — Analista-Tributário da Receita Federal"
BANCA = "FGV"
DESCRICAO = ("Baseado no Edital nº 1/2026 – RFB, de 18/12/2026 (FGV, prova em 21/3/2027). Questões de múltipla escolha "
             "com 5 alternativas, como na FGV, e lei seca do CTN já com as alterações de 2026.")
VERSAO = 1
FONTE = "Conteúdo programático do Edital nº 1/2026 – RFB, de 18 de dezembro de 2026 (Analista-Tributário da Receita Federal do Brasil)"
MODULOS = ["basicos", "especificos"]
LEIS = "leis"
DICAS = "dicas"

# Peso de cada matéria em PONTOS na prova objetiva: básicas valem 1 ponto por questão; específicas, 2 pontos.
PESOS = {
    "Língua Portuguesa": 10, "Língua Inglesa": 8, "Raciocínio Lógico-Matemático e Estatística": 8,
    "Direito Constitucional": 8, "Direito Administrativo": 8,
    "Administração Geral e Pública e Finanças Públicas": 8, "Fluência em Dados": 10,
    "Contabilidade Geral": 32, "Direito Tributário e Previdenciário": 40,
    "Legislação Tributária": 44, "Legislação Aduaneira": 44,
}
PESOS_NOTA = ("Pesos em pontos, conforme o edital: 60 questões básicas de 1 ponto e 80 específicas de 2 pontos (220 no total). "
              "Por isso as matérias específicas ganham mais tempo no ciclo.")

PROVA = {
    "itens": 140, "minutos": 480, "liquida": False,
    "blocos": [
        {"nome": "Módulo I – Conhecimentos Básicos", "itens": 60, "minimo": 30,
         "materias": ["Língua Portuguesa", "Língua Inglesa", "Raciocínio Lógico-Matemático e Estatística",
                      "Direito Constitucional", "Direito Administrativo",
                      "Administração Geral e Pública e Finanças Públicas", "Fluência em Dados"]},
        {"nome": "Módulo II – Conhecimentos Específicos", "itens": 80, "minimo": 40,
         "materias": ["Contabilidade Geral", "Direito Tributário e Previdenciário", "Legislação Tributária", "Legislação Aduaneira"]},
    ],
    "minimo_total": 70,
    "corte": 86,
    "corte_nota": ("Referência: no concurso de 2022 (FGV), a nota de corte do Analista na ampla concorrência foi 61,4% da objetiva "
                   "(86 de 140 pontos, levantamento do Estratégia e do Direção Concursos). Aqui usamos 86 de 140 questões. "
                   "Mínimos do edital de 2026: 50% em cada módulo e nenhuma disciplina zerada. Na prova real as específicas valem 2 pontos; "
                   "no app cada questão vale 1. O tempo total soma as duas provas (4 h de manhã, com a discursiva, e 4 h à tarde)."),
}
