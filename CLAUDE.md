# Como criar ou atualizar um concurso no Concurseiro IA

Este repositório guarda o conteúdo baixado pelo app Android **Concurseiro IA** (código do app em `andreitsbr/concurseiro-ia`). Cada concurso é um pacote JSON em `pacotes/`, gerado a partir de arquivos Python editáveis em `fontes/<id>/`. O app lê `indice.json`, oferece os concursos ao aluno e atualiza sozinho o concurso que ele estuda quando a `VERSAO` aumenta.

Siga este roteiro sempre que o usuário pedir um concurso novo ("faça o concurso dos Bombeiros de SP", "use esta apostila do Banco do Brasil") ou uma atualização ("amplie o INSS").

## 1. Entenda o pedido antes de escrever

Descubra, perguntando só o que não der para descobrir sozinho:

- **Concurso, cargo e órgão.** Ex.: "Soldado PM-SP", "Técnico do Seguro Social".
- **Base do conteúdo:**
  - **Apostila ou edital enviado:** leia o arquivo inteiro. Use os tópicos dele como lista de matérias e assuntos, e o texto dele como fonte do estudo.
  - **"Use o último edital":** pesquise na web o edital mais recente. Prefira o PDF oficial, do órgão ou da banca, e leia o conteúdo programático (objetos de avaliação). Leia também a estrutura da prova: banca, número de itens, formato e peso de cada parte. Registre o número e a data do edital em `FONTE`.
- **Banca e formato da questão:**
  - **Cebraspe:** Certo ou Errado.
  - **FGV, FCC, Vunesp, Cesgranrio e a maioria das outras:** múltipla escolha com 5 alternativas (A a E). Algumas usam 4: confira no edital.

## 2. Monte a estrutura

1. Crie `fontes/<id>/`. O `id` usa letras minúsculas e hífen, sem acento: `bombeiros-sp`, `banco-do-brasil`, `pm-mg`.
2. Copie `fontes/inss/meta.py` e preencha `ID`, `NOME` (sempre com o ano do edital ou da prova, logo depois da sigla: "INSS 2022 — Técnico do Seguro Social", "CCDV-P 2026 — Claude Certified Developer Professional"; o validador recusa nome sem ano), `BANCA`, `DESCRICAO` (1 ou 2 frases, citando o edital), `VERSAO = 1`, `FONTE` e `MODULOS`.
3. Divida o conteúdo em módulos. Por exemplo, `basicos.py` e `especificos.py`, ou um arquivo por matéria quando o edital for grande. Cada módulo tem uma lista `MATERIAS` no formato descrito em `ferramentas/gerar_pacote.py`. Use `fontes/inss/` como modelo.
4. **Matéria** = disciplina do edital, com o mesmo nome do edital ("Noções de Direito Administrativo").
5. **Assunto** = um tópico ou um grupo pequeno de tópicos do edital. O ideal é de 4 a 12 assuntos por matéria. O app agrupa os assuntos em lições de até 5 questões e cria uma trilha por matéria.
6. **Vários cargos no mesmo edital:** escreva o conteúdo uma vez numa pasta comum (ex.: `fontes/_comum_rfb/`, com um módulo por disciplina) e, em cada pacote, monte `MATERIAS` dando a cada matéria o nome que o edital usa para aquele cargo. Use `fontes/rfb-analista/` e `fontes/rfb-auditor/` como modelo. Nomes de módulos da pasta comum não podem repetir os do pacote (`meta`, `basicos`, `leis`, `dicas`).

## 3. Escreva o texto de estudo de cada assunto

- Escreva de 3 a 5 parágrafos curtos, direto ao ponto, com os números, prazos, artigos de lei e exceções que mais caem.
- Escreva com as suas palavras. Não copie trechos longos da apostila nem de sites: resuma e reorganize. Citar a letra da lei é permitido.
- Nada de introdução, histórico desnecessário ou frases vazias. O aluno lê no celular.

## 4. Escreva as questões

Quantidade: comece com **pelo menos 4 questões por assunto**. Para a versão "completa" de um concurso, o alvo é de 8 a 12. Dê mais questões às matérias que valem mais pontos na prova.

Regras de qualidade:

- **Cada questão cobra um fato do texto de estudo do mesmo assunto.** O aluno pode ler o texto antes da lição e precisa encontrar ali a resposta.
- **Imite o estilo da banca.** A Cebraspe troca uma palavra, um prazo ou uma exceção para tornar a afirmação errada. Nas de múltipla escolha, as alternativas erradas devem ser plausíveis, nunca absurdas.
- **Equilibre o gabarito.** No Certo ou Errado, de 40% a 60% de cada. Na múltipla escolha, espalhe a correta entre as letras: o validador avisa se ela se concentrar numa delas.
- **Toda questão tem explicação** (`x`). Comece com "Correto." ou "Errado." quando for Certo ou Errado. Diga o porquê e cite a base legal quando houver (artigo e lei). Se a afirmação estiver errada, mostre a forma certa.
- **Uma única resposta defensável.** Evite "sempre", "nunca", "em regra" e questões que dependam de doutrina divergente ou de jurisprudência controversa.
- **Exatidão acima de tudo.** O aluno vai estudar por isso.
  - Confira prazos, idades, percentuais, quóruns e números de artigos.
  - Na dúvida sobre um fato, pesquise uma fonte oficial (planalto.gov.br, site do órgão) ou deixe a questão de fora.
  - Não use valores que mudam todo ano (teto do INSS, salário mínimo em reais, tabelas de alíquotas por faixa em reais), a menos que o edital cobre e você confira o valor atual.
- **Questões de cálculo:** faça a conta e confira o resultado antes de escrever a alternativa correta.

Formato de cada item da lista de questões:

```python
("Afirmação para julgar.", True, "Correto. Explicação com base legal.")                 # Certo ou Errado
("Enunciado?", ["Alt. A", "Alt. B", "Alt. C", "Alt. D", "Alt. E"], 3, "Explicação.")  # múltipla escolha, índice 3 = D
```

## 4-A. Peso das matérias (ciclo de estudos)

Em `meta.py`, preencha `PESOS` com o número de itens (ou pontos) de cada matéria na prova, usando o nome exato da matéria. O app divide o tempo do ciclo de estudos por esse peso. Se o edital só der o total por bloco (ex.: 50 itens de básicos), reparta por igual dentro do bloco e diga isso em `PESOS_NOTA`, que aparece para o aluno.

## 4-B. Lei seca grifada (concursos com legislação)

Em `meta.py`, ponha `LEIS = "leis"` e crie `fontes/<id>/leis.py` com a lista `LEIS` (formato em `ferramentas/gerar_pacote.py`). Use `fontes/inss/leis.py` como modelo.

- **Texto literal e vigente.** Copie o texto oficial do Planalto, sem os trechos revogados (riscados) e sem as notas "(Redação dada pela...)". `ferramentas/leis.py` extrai o texto vigente de um artigo a partir das capturas do Planalto publicadas em `github.com/Licitei/leis` (`raw.githubusercontent.com/Licitei/leis/main/federal/br-federal-lei-AAAA-MM-DD-NUMERO.md`). Confira a data da captura.
- Escolha os artigos que mais caem e, em cada um, só os dispositivos cobrados. Não altere uma palavra do texto da lei.
- **Grifo:** marque entre `[[ ]]` os prazos, números, exceções e palavras que a banca costuma trocar. Pouco grifo por artigo: se tudo estiver grifado, nada está.
- **Importância:** `alta` (cai muito), `media` (cai às vezes), `baixa` (leitura de apoio). Escreva uma `nota` de uma linha dizendo o que decorar.
- **Questões de literalidade:** de 2 a 7 por artigo, no estilo da banca: a certa repete a lei; a errada troca um prazo, uma palavra ou uma exceção. Equilibre Certo e Errado e cite o artigo na explicação.
- Confira se as questões das matérias continuam de acordo com a redação atual da lei. Se a lei mudou, corrija a questão no mesmo lugar.

## 4-B2. Dicas para decorar (mnemônicos)

Em `meta.py`, ponha `DICAS = "dicas"` e crie `fontes/<id>/dicas.py` com `DICAS = {("Matéria", "Assunto"): "dica"}` (em curso bilíngue, a dica é um par `("inglês", "português")`). Escreva dicas curtas e exatas para os pontos que mais caem: siglas (LIMPE), sequências de números (12-180-10-24) e regras práticas. Use `fontes/inss/dicas.py` como modelo. O app mostra a dica no assunto e na tela de mnemônicos.

## 4-B2b. Como cai na prova e pegadinhas (opcional)

O app monta sozinho, em cada assunto, os cartões "Como cai na prova" (trechos do texto mais cobrados pelas questões, formato da banca e uma questão de exemplo) e "Pegadinhas" (no Certo ou Errado, as afirmações erradas com a forma certa; na múltipla escolha, a alternativa errada mais parecida com a certa e as que o aluno já errou). Por isso, as explicações das questões erradas devem sempre mostrar a forma certa.

Para acrescentar texto próprio, ponha `PROVA_DICAS = "provadicas"` em `meta.py` e crie `fontes/<id>/provadicas.py` com `CAI = {("Matéria", "Assunto"): "como a banca costuma cobrar"}` e `PEG = {("Matéria", "Assunto"): ["troca comum 1", "troca comum 2"]}`. Escreva só o que tiver certeza, de preferência com base em provas anteriores da banca.

## 4-B3. Estrutura da prova e nota de corte (Termômetro e Prova real)

Em `meta.py`, preencha `PROVA` com o número de itens, o tempo em minutos, se a correção é líquida (Cebraspe: um erro anula um acerto), os blocos com seus mínimos e matérias, o mínimo total e a nota de corte de referência, com a fonte em `corte_nota`. Formato em `ferramentas/gerar_pacote.py`; modelo em `fontes/inss/meta.py`. Pesquise a nota de corte do último concurso numa fonte confiável e diga no `corte_nota` como ela foi obtida, porque o app mostra esse texto ao aluno.

## 4-C. Curso com prova em inglês (bilíngue)

Para certificações com prova em inglês, ponha `IDIOMAS = ["en", "pt"]` em `meta.py` e escreva cada texto como par `("inglês", "português")`: os parágrafos do texto de estudo, o enunciado, cada alternativa e a explicação. O formato está em `ferramentas/gerar_pacote.py`, e `fontes/ccdv-p/` é o modelo. O aluno escolhe no app entre inglês com tradução, só inglês ou só português, e a leitura em voz alta usa a voz em inglês.

## 5. Gere, valide e confira

```bash
python3 ferramentas/gerar_pacote.py fontes/<id>
python3 ferramentas/validar.py pacotes/<id>.json      # precisa terminar sem ERRO
python3 ferramentas/gerar_indice.py                   # atualiza indice.json
```

- Corrija todos os erros. Leia os avisos e resolva os que fizerem sentido: assunto sem texto, menos de 3 questões, gabarito concentrado numa letra.
- Faça uma revisão final, lendo o pacote como um professor exigente. Abra o JSON e confira por amostragem uma questão de cada assunto: o enunciado, a resposta e a explicação batem com o texto de estudo e com a lei?
- Atualize a tabela "Concursos publicados" do `README.md`.

## 6. Publique

```bash
git add -A
git commit -m "Pacote <nome do concurso> versão N"
git push
```

Depois de alguns minutos, confira se o arquivo está acessível:

```bash
curl -s https://raw.githubusercontent.com/andreitsbr/concurseiro-conteudo/main/indice.json
```

Na próxima vez que o aluno abrir a tela de concursos no app, o concurso novo aparece. Quem já estuda o concurso recebe a atualização sozinho ao abrir o app.

## 7. Atualizar um concurso existente

- **Nunca renomeie matérias ou assuntos já publicados.** O `id` de cada questão é gerado a partir desses nomes e da posição dela na lista. Se mudar, o progresso do aluno daquela questão se perde.
- **Questões novas entram sempre no fim da lista do assunto.** Para corrigir uma questão, edite o texto dela no mesmo lugar.
- Para retirar uma questão errada, não apague o item da lista, porque isso muda a posição (e o `id`) das seguintes. Substitua-a por uma questão nova e correta no mesmo lugar.
- Assuntos e matérias novos podem entrar em qualquer posição.
- **Aumente `VERSAO` em `meta.py`** a cada publicação. Sem isso, o app não atualiza o concurso no celular dos alunos.
- Edital novo do mesmo concurso: atualize os assuntos que mudaram, acrescente os novos e ajuste `FONTE` e `DESCRICAO`.

## 8. Ao terminar, responda ao usuário com

- O concurso, a base usada (edital ou apostila, com número e data) e o formato das questões.
- Se houver lei seca: quantos artigos e questões de literalidade, e a data do texto legal usado.
- Quantas matérias, assuntos e questões entraram e a versão publicada.
- O que ficou de fora ou precisa de revisão humana, sendo honesto sobre trechos em que você não teve certeza.
- Como baixar no app: toque no nome do concurso no topo da trilha e escolha "Baixar e estudar".

## Limites técnicos

- Um pacote fica guardado no armazenamento do navegador do app (cerca de 5 MB para todos os concursos juntos). Mantenha cada pacote abaixo de **1,5 MB**: o INSS, com 255 questões, tem cerca de 155 KB. Concursos muito grandes podem ser divididos em dois pacotes, por exemplo `pf-basicos` e `pf-especificos`.
- De 2 a 5 alternativas por questão.
- Textos sem HTML nem Markdown: o app mostra texto puro.
