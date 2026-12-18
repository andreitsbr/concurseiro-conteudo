ID = "ccdv-p"
NOME = "CCDV-P 2026 — Claude Certified Developer Professional"
BANCA = "Anthropic · Pearson"
DESCRICAO = ("Preparação bilíngue (inglês e português) para a certificação Claude Certified Developer – Professional "
             "(CCDV-P), guia do exame v1.0 de novembro de 2026: operar sistemas com Claude em produção, em escala.")
VERSAO = 4
FONTE = ("Domínios e pesos do CCDV-P Exam Guide v1.0 (nov/2026), conforme resumos públicos do guia; fatos da API "
         "conferidos na documentação oficial (docs.claude.com / platform.claude.com) em 16/12/2026.")
DICAS = "dicas"   # dicas para decorar (fontes/<id>/dicas.py)
MODULOS = ["agentes_producao", "observabilidade_avaliacao", "custo_seguranca_frota"]
IDIOMAS = ["en", "pt"]

# Peso oficial de cada domínio na prova (%). O ciclo de estudos divide o tempo por esse peso.
PESOS = {
    "Advanced Agent Architecture and Orchestration": 17,
    "Production Integration, Reliability, and Knowledge Grounding": 20,
    "Observability and Production Monitoring": 12,
    "Advanced Debugging and Incident Response": 10,
    "Evaluation Engineering and Quality Assurance": 12,
    "Cost and Latency Optimization at Scale": 8,
    "Runtime Guardrails and Production Security": 11,
    "Agent Fleet Operations for Software Delivery": 10,
}
PESOS_NOTA = "Pesos oficiais dos 8 domínios do guia do exame CCDV-P v1.0 (60 questões pontuadas, 120 minutos, nota mínima 720 de 1000)."

# Estrutura da prova e nota mínima (Termômetro da Aprovação e Prova real).
PROVA = {
    "itens": 60, "minutos": 120, "liquida": False,
    "corte": 43,
    "corte_nota": ("Mínimo oficial: 720 numa escala de 100 a 1.000. A escala não é linear; aqui usamos 72% de acerto "
                   "(43 de 60 questões pontuadas) como aproximação. A prova real tem 70 itens, 10 deles sem pontuação."),
}
