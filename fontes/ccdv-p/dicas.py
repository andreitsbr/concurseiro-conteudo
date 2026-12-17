# Dicas para decorar, bilíngues: ("inglês", "português").
DICAS = {
    ("Advanced Agent Architecture and Orchestration", "Multi-agent orchestration · Orquestração multiagente"):
        ("4x and 15x: agents use about 4 times the tokens of a chat, multi-agent systems about 15 times. Only parallel, valuable work pays for it.",
         "4 e 15: agentes gastam cerca de 4 vezes os tokens de um chat, e sistemas multiagente cerca de 15 vezes. Só trabalho paralelo e valioso compensa."),
    ("Advanced Agent Architecture and Orchestration", "Durable execution and state management · Execução durável e estado"):
        ("Checkpoint + idempotency key = safe resume. The Messages API keeps no state: you own the history.",
         "Checkpoint + chave de idempotência = retomada segura. A Messages API não guarda estado: o histórico é seu."),
    ("Production Integration, Reliability, and Knowledge Grounding", "Reliability engineering for Claude services · Confiabilidade"):
        ("Retry 429, 529 and 500 with backoff and jitter; never retry 400 or 401. 429 is your limit, 529 is everyone's overload. Refusal: fallback model, not the same request.",
         "Repita 429, 529 e 500 com espera e jitter; nunca repita 400 ou 401. 429 é o seu limite, 529 é sobrecarga geral. Recusa: modelo de fallback, não a mesma requisição."),
    ("Production Integration, Reliability, and Knowledge Grounding", "Scale and throughput management · Escala e vazão"):
        ("Batches: 50% off, 100,000 requests or 256 MB, 24 hours to finish, 29 days to download, match by custom_id.",
         "Lotes: 50% de desconto, 100.000 requisições ou 256 MB, 24 horas para terminar, 29 dias para baixar, associação pelo custom_id."),
    ("Production Integration, Reliability, and Knowledge Grounding", "Retrieval and knowledge grounding at scale · Recuperação e ancoragem"):
        ("Wrong RAG answer? Check retrieval first (recall@k). Contextual retrieval: 49% fewer failures, 67% with reranking.",
         "Resposta errada no RAG? Confira a recuperação primeiro (recall@k). Recuperação contextual: 49% menos falhas, 67% com reranking."),
    ("Observability and Production Monitoring", "Production monitoring and alerting · Monitoramento e alertas"):
        ("Alert on burn rate, not on every error. Watch the stop_reason mix: more max_tokens means truncated answers.",
         "Alerte pela taxa de consumo do orçamento de erro, não a cada erro. Observe os stop_reason: mais max_tokens significa respostas cortadas."),
    ("Evaluation Engineering and Quality Assurance", "LLM-as-judge engineering · Engenharia do LLM como juiz"):
        ("Kappa, not percent: chance-corrected agreement. Swap positions to cancel position bias.",
         "Kappa, não porcentagem: concordância corrigida pelo acaso. Troque as posições para anular o viés de posição."),
    ("Cost and Latency Optimization at Scale", "Cost architecture at scale · Arquitetura de custos"):
        ("Cache order T-S-M: tools, system, messages. Stable first, variable last. Write 1.25x (5 min) or 2x (1 hour); read about 0.1x.",
         "Ordem do cache F-S-M: ferramentas, sistema, mensagens. Estável primeiro, variável por último. Gravar 1,25x (5 min) ou 2x (1 hora); ler cerca de 0,1x."),
    ("Cost and Latency Optimization at Scale", "Latency engineering · Engenharia de latência"):
        ("Streaming fixes time to first token, not total time. Fewer output tokens fix total time.",
         "Streaming resolve o tempo até o primeiro token, não o tempo total. Menos tokens de saída resolvem o tempo total."),
    ("Runtime Guardrails and Production Security", "Runtime guardrail systems · Sistemas de guardrails"):
        ("If it must never happen, enforce it in code, not in the prompt.",
         "Se nunca pode acontecer, garanta no código, não no prompt."),
    ("Agent Fleet Operations for Software Delivery", "Organization-wide coding agent configuration · Configuração para toda a organização"):
        ("Managed settings beat everything. Hooks enforce; CLAUDE.md suggests.",
         "Configuração gerenciada vence tudo. Hooks garantem; o CLAUDE.md sugere."),
}
