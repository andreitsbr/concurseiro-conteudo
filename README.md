# Concurseiro IA — conteúdo dos concursos

Pacotes de questões e textos de estudo baixados pelo app [Concurseiro IA](https://github.com/andreitsbr/concurseiro-ia). Cada concurso é um arquivo em `pacotes/`. O app lê `indice.json` para saber quais concursos existem e qual é a versão mais nova de cada um.

## Como um concurso entra no app

1. Envie a apostila (PDF) do concurso para o Claude e peça o pacote.
2. O Claude lê a apostila, separa matérias e assuntos, escreve o texto de estudo de cada assunto e cria as questões comentadas no formato abaixo.
3. O pacote é gerado com `ferramentas/gerar_pacote.py`, passa por `ferramentas/validar.py`, e o índice é refeito com `ferramentas/gerar_indice.py`.
4. Ao publicar aqui, o app oferece o concurso novo. Quem já estuda aquele concurso recebe a atualização sozinho ao abrir o app, sem perder o progresso (as questões mantêm o mesmo `id`).

Para atualizar um concurso (apostila nova, mais questões, correções), edite o pacote e **aumente o campo `versao`**.

## Concursos publicados

| Concurso | Base | Questões | Fonte do conteúdo |
| --- | --- | --- | --- |
| INSS 2022 — Técnico do Seguro Social | Edital nº 1/2022 (Cebraspe) | 255 + 97 de lei seca (34 artigos), Certo ou Errado | `fontes/inss/` |
| CCDV-P 2026 — Claude Certified Developer Professional | Exam Guide v1.0 (nov/2026), Anthropic · Pearson | 123, múltipla escolha (4 alternativas), bilíngue inglês e português | `fontes/ccdv-p/` |
| RFB 2026 — Analista-Tributário da Receita Federal | Edital nº 1/2026 – RFB, de 18/12/2026 (FGV) | 273 + 31 de lei seca (13 artigos do CTN e da CF), múltipla escolha (5 alternativas) | `fontes/rfb-analista/` e `fontes/_comum_rfb/` |
| RFB 2026 — Auditor-Fiscal da Receita Federal | Edital nº 1/2026 – RFB, de 18/12/2026 (FGV) | 337 + 31 de lei seca (13 artigos do CTN e da CF), múltipla escolha (5 alternativas) | `fontes/rfb-auditor/` e `fontes/_comum_rfb/` |
| O Jogo da Vida 1925 — Florence Scovel Shinn | Livro *The Game of Life and How to Play It* (1925, domínio público, Project Gutenberg nº 74878) | 120, múltipla escolha (4 alternativas), 10 capítulos e 30 afirmações para decorar | `fontes/jogo-da-vida/` |
| As 48 Leis do Poder 1998 — Robert Greene | Livro *The 48 Laws of Power* (1998; edição brasileira da Rocco), com resumos próprios | 192, múltipla escolha (4 alternativas), 48 leis em 8 partes | `fontes/48-leis/` |

Os pacotes gerados a partir de um edital ou apostila ficam com a fonte editável em `fontes/<concurso>/`. O passo a passo completo para criar ou atualizar um concurso está em [`CLAUDE.md`](CLAUDE.md): é o roteiro que o Claude segue no app de computador ou no Claude Code.

## Formato do pacote

```json
{
  "id": "inss",
  "nome": "INSS — Técnico do Seguro Social",
  "banca": "Cebraspe",
  "descricao": "Conhecimentos gerais e específicos do edital.",
  "versao": 1,
  "atualizado": "2026-12-16",
  "fonte": "Apostila enviada pelo usuário",
  "materias": [
    {
      "nome": "Língua Portuguesa",
      "assuntos": [
        {
          "nome": "Crase",
          "texto": ["Parágrafo 1 do texto de estudo.", "Parágrafo 2."],
          "questoes": [
            {
              "id": "inss-pt-crase-01",
              "e": "Enunciado da questão.",
              "o": ["Alternativa A", "Alternativa B", "Alternativa C", "Alternativa D", "Alternativa E"],
              "c": 0,
              "x": "Explicação da resposta correta."
            }
          ]
        }
      ]
    }
  ]
}
```

Regras:

- `id` do pacote: letras minúsculas, sem espaço (`inss`, `bombeiros-sp`).
- `id` de cada questão: único e **nunca muda** entre versões, porque o progresso do aluno fica ligado a ele.
- `o`: de 2 a 5 alternativas. Para provas de Certo ou Errado (Cebraspe), use `["Certo", "Errado"]`.
- `c`: posição da alternativa correta, começando em 0.
- `texto`: o texto de estudo do assunto, em parágrafos curtos.
