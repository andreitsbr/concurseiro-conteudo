# Dados do pacote Receita Federal 2026 — Auditor-Fiscal. Aumente VERSAO a cada publicação com mudanças.
ID = "rfb-auditor"
NOME = "RFB 2026 — Auditor-Fiscal da Receita Federal"
BANCA = "FGV"
DESCRICAO = ("Baseado no Edital nº 1/2026 – RFB, de 18/12/2026 (FGV, prova em 21/3/2027). Questões de múltipla escolha "
             "com 5 alternativas, como na FGV, e lei seca do CTN já com as alterações de 2026.")
VERSAO = 1
FONTE = "Conteúdo programático do Edital nº 1/2026 – RFB, de 18 de dezembro de 2026 (Auditor-Fiscal da Receita Federal do Brasil)"
MODULOS = ["basicos", "especificos"]
LEIS = "leis"
DICAS = "dicas"

PESOS = {
    "Língua Portuguesa": 10, "Língua Inglesa": 6, "Raciocínio Lógico-Matemático e Estatística": 6,
    "Direito Constitucional": 8, "Direito Administrativo": 8, "Economia e Finanças Públicas": 6,
    "Administração Geral e Pública": 6, "Fluência em Dados": 10,
    "Contabilidade Geral e Avançada": 24, "Auditoria": 20, "Direito Tributário": 24, "Direito Previdenciário": 20,
    "Legislação Tributária": 24, "Comércio Internacional": 24, "Legislação Aduaneira": 24,
}
PESOS_NOTA = ("Pesos em pontos, conforme o edital: 60 questões básicas de 1 ponto e 80 específicas de 2 pontos (220 no total). "
              "Por isso as matérias específicas ganham mais tempo no ciclo.")

PROVA = {
    "itens": 140, "minutos": 480, "liquida": False,
    "blocos": [
        {"nome": "Módulo I – Conhecimentos Básicos", "itens": 60, "minimo": 30,
         "materias": ["Língua Portuguesa", "Língua Inglesa", "Raciocínio Lógico-Matemático e Estatística",
                      "Direito Constitucional", "Direito Administrativo", "Economia e Finanças Públicas",
                      "Administração Geral e Pública", "Fluência em Dados"]},
        {"nome": "Módulo II – Conhecimentos Específicos", "itens": 80, "minimo": 40,
         "materias": ["Contabilidade Geral e Avançada", "Auditoria", "Direito Tributário", "Direito Previdenciário",
                      "Legislação Tributária", "Comércio Internacional", "Legislação Aduaneira"]},
    ],
    "minimo_total": 70,
    "corte": 86,
    "corte_nota": ("Referência aproximada: no concurso de 2022 (FGV), a nota de corte do Analista na ampla concorrência foi 61,4% da objetiva "
                   "(86 de 140). Não encontramos o corte do Auditor confirmado em fonte confiável; ele tende a ser maior, então trate 86 "
                   "como piso. Mínimos do edital de 2026: 50% em cada módulo e nenhuma disciplina zerada. Na prova real as específicas "
                   "valem 2 pontos; no app cada questão vale 1."),
}
