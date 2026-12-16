# Lei seca grifada do INSS. Texto VIGENTE copiado do Planalto (via capturas do repositório
# público Licitei/leis, conferidas em 16/12/2026). Trechos entre [[ ]] aparecem grifados no app.
# Importância: "alta" (cai muito), "media" (cai às vezes), "baixa" (leitura de apoio).
# Cada artigo: (referência, importância, nota, [linhas do texto], [questões de literalidade]).
# As mesmas regras das MATERIAS valem aqui: nunca renomeie a lei nem a referência de um artigo
# publicado e acrescente questões novas sempre no fim da lista.
LEIS = [('Lei nº 8.213/1991 · Plano de Benefícios',
  'https://www.planalto.gov.br/ccivil_03/leis/l8213cons.htm',
  [('Art. 15',
    'alta',
    'Período de graça: o artigo mais cobrado sobre qualidade de segurado. Decore cada prazo.',
    ['Art. 15. Mantém a qualidade de segurado, independentemente de contribuições:',
     'I - [[sem limite de prazo]], quem está em gozo de benefício, [[exceto do auxílio-acidente]];',
     'II - [[até 12 (doze) meses após a cessação das contribuições]], o segurado que deixar de exercer atividade '
     'remunerada abrangida pela Previdência Social ou estiver suspenso ou licenciado sem remuneração;',
     'III - até 12 (doze) meses após cessar a segregação, o segurado acometido de doença de segregação compulsória;',
     'IV - até 12 (doze) meses após o livramento, o segurado retido ou recluso;',
     'V - [[até 3 (três) meses após o licenciamento]], o segurado incorporado às Forças Armadas para prestar serviço '
     'militar;',
     'VI - [[até 6 (seis) meses após a cessação das contribuições, o segurado facultativo]].',
     '§ 1º O prazo do inciso II será prorrogado para [[até 24 (vinte e quatro) meses]] se o segurado já tiver pago '
     '[[mais de 120 (cento e vinte) contribuições mensais sem interrupção]] que acarrete a perda da qualidade de '
     'segurado.',
     '§ 2º Os prazos do inciso II ou do § 1º serão [[acrescidos de 12 (doze) meses para o segurado desempregado]], '
     'desde que comprovada essa situação pelo registro no órgão próprio do Ministério do Trabalho e da Previdência '
     'Social.',
     '§ 3º Durante os prazos deste artigo, o segurado conserva todos os seus direitos perante a Previdência Social.',
     '§ 4º A perda da qualidade de segurado ocorrerá [[no dia seguinte ao do término do prazo]] fixado no Plano de '
     'Custeio da Seguridade Social para recolhimento da contribuição referente ao mês imediatamente posterior ao do '
     'final dos prazos fixados neste artigo e seus parágrafos.'],
    [('Mantém a qualidade de segurado, sem limite de prazo, quem está em gozo de benefício, exceto do '
      'auxílio-acidente.',
      True,
      'Correto. Art. 15, I, da Lei nº 8.213/1991, literalmente.'),
     ('Mantém a qualidade de segurado, sem limite de prazo, quem está em gozo de qualquer benefício, inclusive do '
      'auxílio-acidente.',
      False,
      'Errado. O inciso I excetua o auxílio-acidente: "exceto do auxílio-acidente".'),
     ('O segurado facultativo mantém a qualidade de segurado até 12 meses após a cessação das contribuições.',
      False,
      'Errado. Para o facultativo, o prazo é de até 6 meses (art. 15, VI). O de 12 meses é do inciso II.'),
     ('O segurado incorporado às Forças Armadas para prestar serviço militar mantém a qualidade de segurado até 3 '
      'meses após o licenciamento.',
      True,
      'Correto. Art. 15, V.'),
     ('O prazo do inciso II será prorrogado para até 24 meses se o segurado já tiver pago mais de 120 contribuições '
      'mensais, ainda que com interrupção que acarrete a perda da qualidade de segurado.',
      False,
      'Errado. O § 1º exige mais de 120 contribuições "sem interrupção que acarrete a perda da qualidade de '
      'segurado".'),
     ('Os prazos do inciso II ou do § 1º serão acrescidos de 12 meses para o segurado desempregado, desde que '
      'comprovada essa situação pelo registro no órgão próprio do Ministério do Trabalho e da Previdência Social.',
      True,
      'Correto. Art. 15, § 2º.'),
     ('A perda da qualidade de segurado ocorre no próprio dia do término dos prazos fixados no art. 15.',
      False,
      'Errado. Ocorre no dia seguinte ao do término do prazo para recolher a contribuição do mês imediatamente '
      'posterior ao fim dos prazos (art. 15, § 4º).')]),
   ('Art. 16',
    'alta',
    'Classes de dependentes. A classe I exclui as demais, e só ela tem dependência presumida.',
    ['Art. 16. São beneficiários do Regime Geral de Previdência Social, na condição de dependentes do segurado:',
     'I - o cônjuge, a companheira, o companheiro e o [[filho não emancipado]], de qualquer condição, [[menor de 21 '
     '(vinte e um) anos]] ou inválido ou que tenha deficiência intelectual ou mental ou deficiência grave;',
     'II - [[os pais]];',
     'III - [[o irmão não emancipado]], de qualquer condição, menor de 21 (vinte e um) anos ou inválido ou que tenha '
     'deficiência intelectual ou mental ou deficiência grave;',
     '§ 1º A existência de dependente de qualquer das classes deste artigo [[exclui do direito às prestações os das '
     'classes seguintes]].',
     '§ 2º O enteado, [[o menor sob tutela e o menor sob guarda judicial equiparam-se a filho]], mediante declaração '
     'do segurado e desde que não possuam condições suficientes para o próprio sustento e educação.',
     '§ 3º Considera-se companheira ou companheiro a pessoa que, sem ser casada, mantém união estável com o segurado '
     'ou com a segurada, de acordo com o § 3º do art. 226 da Constituição Federal.',
     '§ 4º A dependência econômica das pessoas indicadas no inciso I [[é presumida]] e a das demais [[deve ser '
     'comprovada]]',
     '§ 7º Será [[excluído definitivamente]] da condição de dependente quem tiver sido condenado criminalmente por '
     'sentença com trânsito em julgado, como autor, coautor ou partícipe de homicídio doloso, ou de tentativa desse '
     'crime, cometido contra a pessoa do segurado, ressalvados os absolutamente incapazes e os inimputáveis.'],
    [('A existência de dependente de qualquer das classes do art. 16 exclui do direito às prestações os das classes '
      'seguintes.',
      True,
      'Correto. Art. 16, § 1º.'),
     ('A dependência econômica do cônjuge, do companheiro e do filho é presumida, e a das demais classes deve ser '
      'comprovada.',
      True,
      'Correto. Art. 16, § 4º: a dependência das pessoas do inciso I é presumida; a das demais deve ser comprovada.'),
     ('São dependentes de segunda classe os pais e os irmãos não emancipados menores de 21 anos.',
      False,
      'Errado. Os pais são a classe II (inciso II). O irmão forma uma classe própria, a III (inciso III).'),
     ('O enteado, o menor sob tutela e o menor sob guarda judicial equiparam-se a filho, mediante declaração do '
      'segurado e desde que não possuam condições suficientes para o próprio sustento e educação.',
      True,
      'Correto. Art. 16, § 2º, com a redação da Lei nº 15.108/2025, que incluiu o menor sob guarda judicial.'),
     ('O filho emancipado menor de 21 anos é dependente do segurado na classe I.',
      False,
      'Errado. O inciso I fala em filho "não emancipado", menor de 21 anos ou inválido ou com deficiência intelectual, '
      'mental ou grave.'),
     ('Será excluído definitivamente da condição de dependente quem tiver sido condenado criminalmente, com trânsito '
      'em julgado, como autor, coautor ou partícipe de homicídio doloso, ou de tentativa desse crime, contra o '
      'segurado, ressalvados os absolutamente incapazes e os inimputáveis.',
      True,
      'Correto. Art. 16, § 7º.')]),
   ('Art. 24',
    'media',
    'Conceito de carência: conta contribuições mensais, não tempo de serviço.',
    ['Art. 24. Período de carência é o [[número mínimo de contribuições mensais indispensáveis]] para que o '
     'beneficiário faça jus ao benefício, consideradas a partir do transcurso do primeiro dia dos meses de suas '
     'competências.'],
    [('Período de carência é o número mínimo de contribuições mensais indispensáveis para que o beneficiário faça jus '
      'ao benefício.',
      True,
      'Correto. Art. 24, caput.'),
     ('Período de carência é o tempo mínimo de serviço, contado em anos, indispensável para que o beneficiário faça '
      'jus ao benefício.',
      False,
      'Errado. A carência é contada em contribuições mensais (art. 24).')]),
   ('Art. 25',
    'alta',
    'Tabela de carências: 12, 180, 10 e 24 contribuições.',
    ['Art. 25. A concessão das prestações pecuniárias do Regime Geral de Previdência Social depende dos seguintes '
     'períodos de carência, ressalvado o disposto no art. 26:',
     'I - auxílio-doença e aposentadoria por invalidez: [[12 (doze) contribuições mensais]];',
     'II - aposentadoria por idade, aposentadoria por tempo de serviço e aposentadoria especial: [[180 contribuições '
     'mensais]].',
     'III - salário-maternidade para as seguradas de que tratam os incisos V e VII do caput do art. 11 e o art. 13 '
     'desta Lei: [[10 (dez) contribuições mensais]], respeitado o disposto no parágrafo único do art. 39 desta Lei; e',
     'IV - auxílio-reclusão: [[24 (vinte e quatro) contribuições mensais]].'],
    [('A carência do auxílio-reclusão é de 24 contribuições mensais.',
      True,
      'Correto. Art. 25, IV, incluído pela Lei nº 13.846/2019.'),
     ('A carência do auxílio-doença e da aposentadoria por invalidez é de 10 contribuições mensais.',
      False,
      'Errado. São 12 contribuições mensais (art. 25, I). As 10 são do salário-maternidade das seguradas do inciso '
      'III.'),
     ('A carência da aposentadoria por idade, por tempo de serviço e especial é de 180 contribuições mensais.',
      True,
      'Correto. Art. 25, II.'),
     ('O salário-maternidade das seguradas contribuinte individual, especial e facultativa exige carência de 12 '
      'contribuições mensais.',
      False,
      'Errado. São 10 contribuições mensais (art. 25, III, que remete aos incisos V e VII do art. 11 e ao art. 13).')]),
   ('Art. 26',
    'alta',
    'Benefícios sem carência. Cuidado com a lista de doenças atualizada a cada 3 anos.',
    ['Art. 26. [[Independe de carência]] a concessão das seguintes prestações:',
     'I - [[pensão por morte, salário-família e auxílio-acidente]];',
     'II - auxílio-doença e aposentadoria por invalidez nos casos de [[acidente de qualquer natureza ou causa]] e de '
     'doença profissional ou do trabalho, bem como nos casos de segurado que, após filiar-se ao RGPS, for acometido de '
     'alguma das doenças e afecções especificadas em lista elaborada pelos Ministérios da Saúde e da Previdência '
     'Social, [[atualizada a cada 3 (três) anos]], de acordo com os critérios de estigma, deformação, mutilação, '
     'deficiência ou outro fator que lhe confira especificidade e gravidade que mereçam tratamento particularizado;',
     'IV - [[serviço social]];',
     'V - [[reabilitação profissional]].',
     'VI – salário-maternidade para as seguradas [[empregada, trabalhadora avulsa e empregada doméstica]].'],
    [('Independem de carência a pensão por morte, o salário-família e o auxílio-acidente.',
      True,
      'Correto. Art. 26, I.'),
     ('A lista de doenças que dispensam carência para o auxílio-doença é elaborada pelos Ministérios da Saúde e da '
      'Previdência Social e atualizada a cada 5 anos.',
      False,
      'Errado. A lista é atualizada a cada 3 anos (art. 26, II).'),
     ('O salário-maternidade da segurada empregada doméstica independe de carência.',
      True,
      'Correto. Art. 26, VI: empregada, trabalhadora avulsa e empregada doméstica.'),
     ('A reabilitação profissional depende do cumprimento de carência de 12 contribuições.',
      False,
      'Errado. A reabilitação profissional independe de carência (art. 26, V).')]),
   ('Art. 27-A',
    'media',
    'Recuperar a carência depois de perder a qualidade de segurado: metade dos prazos.',
    ['Art. 27-A Na hipótese de perda da qualidade de segurado, para fins da concessão dos benefícios de '
     'auxílio-doença, de aposentadoria por invalidez, de salário-maternidade e de auxílio-reclusão, o segurado deverá '
     'contar, a partir da data da nova filiação à Previdência Social, com [[metade dos períodos]] previstos nos '
     'incisos I, III e IV do caput do art. 25 desta Lei.'],
    [('Havendo perda da qualidade de segurado, para nova concessão de auxílio-doença, o segurado deverá contar, a '
      'partir da nova filiação, com metade da carência prevista no art. 25.',
      True,
      'Correto. Art. 27-A: metade dos períodos dos incisos I, III e IV do art. 25.'),
     ('Havendo perda da qualidade de segurado, para nova concessão de salário-maternidade, a segurada deverá cumprir '
      'novamente a carência integral do art. 25.',
      False,
      'Errado. Basta metade dos períodos previstos (art. 27-A).')]),
   ('Art. 41-A',
    'media',
    'Reajuste anual pelo INPC e prazo do primeiro pagamento.',
    ['Art. 41-A. O valor dos benefícios em manutenção será reajustado, [[anualmente]], [[na mesma data do reajuste do '
     'salário mínimo]], pro rata, de acordo com suas respectivas datas de início ou do último reajustamento, com base '
     'no [[Índice Nacional de Preços ao Consumidor - INPC]], apurado pela Fundação Instituto Brasileiro de Geografia e '
     'Estatística - IBGE.',
     '§ 5º O primeiro pagamento do benefício será efetuado [[até quarenta e cinco dias]] após a data da apresentação, '
     'pelo segurado, da documentação necessária a sua concessão.'],
    [('O valor dos benefícios em manutenção será reajustado anualmente, na mesma data do reajuste do salário mínimo, '
      'com base no INPC.',
      True,
      'Correto. Art. 41-A, caput.'),
     ('O primeiro pagamento do benefício será efetuado até trinta dias após a apresentação, pelo segurado, da '
      'documentação necessária à sua concessão.',
      False,
      'Errado. O prazo é de até quarenta e cinco dias (art. 41-A, § 5º).')]),
   ('Art. 60',
    'alta',
    'Auxílio-doença do empregado: os 15 primeiros dias são da empresa; o INSS paga a partir do 16º.',
    ['Art. 60. O auxílio-doença será devido ao segurado empregado [[a contar do décimo sexto dia do afastamento]] da '
     'atividade, e, no caso dos demais segurados, [[a contar da data do início da incapacidade]] e enquanto ele '
     'permanecer incapaz.',
     '§ 1º Quando requerido por segurado afastado da atividade [[por mais de 30 (trinta) dias]], o auxílio-doença será '
     'devido a contar [[da data da entrada do requerimento]].',
     '§ 3º Durante os [[primeiros quinze dias consecutivos]] ao do afastamento da atividade por motivo de doença, '
     '[[incumbirá à empresa pagar]] ao segurado empregado o seu salário integral.'],
    [('O auxílio-doença será devido ao segurado empregado a contar do décimo sexto dia do afastamento da atividade.',
      True,
      'Correto. Art. 60, caput.'),
     ('Para o segurado contribuinte individual, o auxílio-doença é devido a contar do décimo sexto dia do afastamento.',
      False,
      'Errado. Para os demais segurados, é devido a contar da data do início da incapacidade (art. 60, caput).'),
     ('Quando requerido por segurado afastado da atividade por mais de 30 dias, o auxílio-doença será devido a contar '
      'da data da entrada do requerimento.',
      True,
      'Correto. Art. 60, § 1º.'),
     ('Durante os primeiros trinta dias consecutivos de afastamento por doença, incumbe à empresa pagar ao empregado o '
      'seu salário integral.',
      False,
      'Errado. São os primeiros quinze dias consecutivos (art. 60, § 3º).')]),
   ('Art. 61',
    'alta',
    'Valor do auxílio-doença: 91% do salário de benefício.',
    ['Art. 61. O auxílio-doença, [[inclusive o decorrente de acidente do trabalho]], consistirá numa renda mensal '
     'correspondente a [[91% (noventa e um por cento)]] do salário-de-benefício, observado o disposto na Seção III, '
     'especialmente no art. 33 desta Lei.'],
    [('O auxílio-doença, inclusive o decorrente de acidente do trabalho, consiste numa renda mensal de 91% do salário '
      'de benefício.',
      True,
      'Correto. Art. 61.'),
     ('O auxílio-doença decorrente de acidente do trabalho corresponde a 100% do salário de benefício.',
      False,
      'Errado. O art. 61 fixa 91% do salário de benefício, "inclusive o decorrente de acidente do trabalho".')]),
   ('Art. 71',
    'alta',
    'Salário-maternidade: 120 dias, começando entre 28 dias antes do parto e a data dele.',
    ['Art. 71. O salário-maternidade é devido à segurada da Previdência Social, durante [[120 (cento e vinte) dias]], '
     'com início no período entre [[28 (vinte e oito) dias antes do parto]] e a data de ocorrência deste, observadas '
     'as situações e condições previstas na legislação no que concerne à proteção à maternidade.'],
    [('O salário-maternidade é devido durante 120 dias, com início no período entre 28 dias antes do parto e a data de '
      'ocorrência deste.',
      True,
      'Correto. Art. 71, caput.'),
     ('O salário-maternidade é devido durante 120 dias, com início no período entre 30 dias antes do parto e a data de '
      'ocorrência deste.',
      False,
      'Errado. O início pode ser a partir de 28 dias antes do parto (art. 71).')]),
   ('Art. 71-A',
    'media',
    'Adoção: salário-maternidade de 120 dias, pago diretamente pela Previdência.',
    ['Art. 71-A. Ao segurado ou segurada da Previdência Social [[que adotar ou obtiver guarda judicial para fins de '
     'adoção]] de criança é devido salário-maternidade pelo período de [[120 (cento e vinte) dias]].',
     '§ 1º O salário-maternidade de que trata este artigo será [[pago diretamente pela Previdência Social]].'],
    [('Ao segurado ou segurada que adotar ou obtiver guarda judicial para fins de adoção de criança é devido '
      'salário-maternidade por 120 dias.',
      True,
      'Correto. Art. 71-A, caput. Vale também para o segurado homem.'),
     ('O salário-maternidade decorrente de adoção é pago pela empresa, que depois compensa o valor nas contribuições.',
      False,
      'Errado. É pago diretamente pela Previdência Social (art. 71-A, § 1º).')]),
   ('Art. 77',
    'alta',
    'Rateio e duração da pensão do cônjuge: a tabela por idade cai muito.',
    ['Art. 77. A pensão por morte, havendo mais de um pensionista, será [[rateada entre todos em parte iguais]].',
     '§ 1º [[Reverterá em favor dos demais]] a parte daquele cujo direito à pensão cessar.',
     '§ 2º O direito à percepção da cota individual cessará:',
     'I - pela morte do pensionista;',
     'II - para o filho, a pessoa a ele equiparada ou o irmão, de ambos os sexos, [[ao completar vinte e um anos de '
     'idade]], salvo se for inválido ou tiver deficiência intelectual ou mental ou deficiência grave;',
     'V - para cônjuge ou companheiro:',
     'a) se inválido ou com deficiência, pela cessação da invalidez ou pelo afastamento da deficiência, respeitados os '
     'períodos mínimos decorrentes da aplicação das alíneas “b” e “c”;',
     'b) [[em 4 (quatro) meses]], se o óbito ocorrer sem que o segurado tenha vertido [[18 (dezoito) contribuições '
     'mensais]] ou se o casamento ou a união estável tiverem sido iniciados em [[menos de 2 (dois) anos antes do '
     'óbito]] do segurado;',
     'c) transcorridos os seguintes períodos, estabelecidos de acordo com a idade do beneficiário na data de óbito do '
     'segurado, se o óbito ocorrer depois de vertidas 18 (dezoito) contribuições mensais e pelo menos 2 (dois) anos '
     'após o início do casamento ou da união estável:',
     '1) [[3 (três) anos, com menos de 21]] (vinte e um) anos de idade;',
     '2) 6 (seis) anos, entre 21 (vinte e um) e 26 (vinte e seis) anos de idade;',
     '3) 10 (dez) anos, entre 27 (vinte e sete) e 29 (vinte e nove) anos de idade;',
     '4) 15 (quinze) anos, entre 30 (trinta) e 40 (quarenta) anos de idade;',
     '5) 20 (vinte) anos, entre 41 (quarenta e um) e 43 (quarenta e três) anos de idade;',
     '6) [[vitalícia, com 44 (quarenta e quatro) ou mais anos]] de idade.'],
    [('A pensão por morte, havendo mais de um pensionista, será rateada entre todos em partes iguais, e reverterá em '
      'favor dos demais a parte daquele cujo direito cessar.',
      True,
      'Correto. Art. 77, caput e § 1º.'),
     ('A cota do cônjuge cessa em 4 meses se o óbito ocorrer sem que o segurado tenha vertido 12 contribuições '
      'mensais.',
      False,
      'Errado. O número é 18 contribuições mensais (art. 77, § 2º, V, b).'),
     ('A pensão do cônjuge com 44 anos ou mais na data do óbito, cumpridos os demais requisitos, é vitalícia.',
      True,
      'Correto. Art. 77, § 2º, V, c, 6.'),
     ('O cônjuge com menos de 21 anos na data do óbito, cumpridos os requisitos da alínea c, recebe a pensão por 6 '
      'anos.',
      False,
      'Errado. Com menos de 21 anos, são 3 anos. Os 6 anos valem para quem tem entre 21 e 26 anos (art. 77, § 2º, V, '
      'c, 1 e 2).'),
     ('Para o filho, o direito à cota da pensão cessa ao completar 21 anos, salvo se for inválido ou tiver deficiência '
      'intelectual ou mental ou deficiência grave.',
      True,
      'Correto. Art. 77, § 2º, II.')]),
   ('Art. 86',
    'alta',
    'Auxílio-acidente: indenização de 50%, até a véspera da aposentadoria. Não se acumula com aposentadoria.',
    ['Art. 86. O auxílio-acidente será concedido, [[como indenização]], ao segurado quando, após consolidação das '
     'lesões decorrentes de [[acidente de qualquer natureza]], resultarem seqüelas que impliquem redução da capacidade '
     'para o trabalho que habitualmente exercia.',
     '§ 1º O auxílio-acidente mensal corresponderá a [[cinqüenta por cento do salário-de-benefício]] e será devido, '
     'observado o disposto no § 5º, [[até a véspera do início de qualquer aposentadoria]] ou até a data do óbito do '
     'segurado.',
     '§ 2º O auxílio-acidente será devido a partir do [[dia seguinte ao da cessação do auxílio-doença]], '
     'independentemente de qualquer remuneração ou rendimento auferido pelo acidentado, [[vedada sua acumulação com '
     'qualquer aposentadoria]].',
     '§ 3º O recebimento de salário ou concessão de outro benefício, exceto de aposentadoria, observado o disposto no '
     '§ 5º, não prejudicará a continuidade do recebimento do auxílio-acidente.'],
    [('O auxílio-acidente mensal corresponde a cinquenta por cento do salário de benefício e é devido até a véspera do '
      'início de qualquer aposentadoria ou até o óbito.',
      True,
      'Correto. Art. 86, § 1º.'),
     ('O auxílio-acidente mensal e vitalício corresponde a cinquenta por cento do salário de benefício.',
      False,
      'Errado. Esse era o texto antigo, já revogado. Hoje o benefício vai até a véspera de qualquer aposentadoria ou '
      'até o óbito (art. 86, § 1º).'),
     ('O auxílio-acidente é devido a partir do dia seguinte ao da cessação do auxílio-doença, vedada sua acumulação '
      'com qualquer aposentadoria.',
      True,
      'Correto. Art. 86, § 2º.'),
     ('O auxílio-acidente somente é concedido em caso de acidente do trabalho.',
      False,
      'Errado. O caput fala em "acidente de qualquer natureza".')]),
   ('Art. 93',
    'media',
    'Cota de vagas para reabilitados e pessoas com deficiência: de 2% a 5%, a partir de 100 empregados.',
    ['Art. 93. A empresa com [[100 (cem) ou mais empregados]] está obrigada a preencher [[de 2% (dois por cento) a 5% '
     '(cinco por cento)]] dos seus cargos com beneficiários reabilitados ou pessoas portadoras de deficiência, '
     'habilitadas, na seguinte proporção:',
     'I - até 200 empregados: 2%;',
     'II - de 201 a 500: 3%;',
     'III - de 501 a 1.000: 4%;',
     'IV - de 1.001 em diante: 5%.'],
    [('A empresa com 100 ou mais empregados está obrigada a preencher de 2% a 5% dos seus cargos com beneficiários '
      'reabilitados ou pessoas com deficiência, habilitadas.',
      True,
      'Correto. Art. 93, caput.'),
     ('A empresa com 600 empregados deve reservar 3% dos cargos para beneficiários reabilitados ou pessoas com '
      'deficiência.',
      False,
      'Errado. De 501 a 1.000 empregados, a proporção é de 4% (art. 93, III).')]),
   ('Art. 103',
    'alta',
    'Decadência de 10 anos para revisar o benefício; prescrição de 5 anos das parcelas.',
    ['Art. 103. O prazo de decadência do direito ou da ação do segurado ou beneficiário para a revisão do ato de '
     'concessão, indeferimento, cancelamento ou cessação de benefício e do ato de deferimento, indeferimento ou não '
     'concessão de revisão de benefício [[é de 10 (dez) anos]], contado:',
     'I - do dia primeiro do mês subsequente ao do recebimento da primeira prestação ou da data em que a prestação '
     'deveria ter sido paga com o valor revisto; ou',
     'II - do dia em que o segurado tomar conhecimento da decisão de indeferimento, cancelamento ou cessação do seu '
     'pedido de benefício ou da decisão de deferimento ou indeferimento de revisão de benefício, no âmbito '
     'administrativo.',
     'Parágrafo único. [[Prescreve em cinco anos]], a contar da data em que deveriam ter sido pagas, toda e qualquer '
     'ação para haver prestações vencidas ou quaisquer restituições ou diferenças devidas pela Previdência Social, '
     '[[salvo o direito dos menores, incapazes e ausentes]], na forma do Código Civil.'],
    [('O prazo de decadência do direito do segurado de pedir a revisão do ato de concessão de benefício é de 10 anos.',
      True,
      'Correto. Art. 103, caput.'),
     ('Prescreve em dez anos a ação para haver prestações vencidas devidas pela Previdência Social.',
      False,
      'Errado. Prescreve em cinco anos (art. 103, parágrafo único).'),
     ('A prescrição quinquenal das prestações vencidas não corre contra os menores, incapazes e ausentes, na forma do '
      'Código Civil.',
      True,
      'Correto. Art. 103, parágrafo único, parte final.')]),
   ('Art. 103-A',
    'alta',
    'O INSS tem 10 anos para anular atos favoráveis ao beneficiário, salvo má-fé. Não confunda com os 5 anos da Lei nº '
    '9.784/1999.',
    ['Art. 103-A. O direito da Previdência Social de anular os atos administrativos de que decorram efeitos favoráveis '
     'para os seus beneficiários [[decai em dez anos]], contados da data em que foram praticados, [[salvo comprovada '
     'má-fé]].',
     '§ 1º No caso de efeitos patrimoniais contínuos, o prazo decadencial contar-se-á [[da percepção do primeiro '
     'pagamento]].'],
    [('O direito da Previdência Social de anular os atos administrativos de que decorram efeitos favoráveis para os '
      'seus beneficiários decai em dez anos, salvo comprovada má-fé.',
      True,
      'Correto. Art. 103-A, caput.'),
     ('O direito da Previdência Social de anular atos favoráveis aos beneficiários decai em cinco anos, como na Lei nº '
      '9.784/1999.',
      False,
      'Errado. A lei especial fixa dez anos (art. 103-A). Os cinco anos são a regra geral do art. 54 da Lei nº '
      '9.784/1999.')])]),
 ('Lei nº 8.742/1993 · LOAS',
  'https://www.planalto.gov.br/ccivil_03/leis/l8742.htm',
  [('Art. 20',
    'alta',
    'BPC: um salário mínimo à pessoa com deficiência e ao idoso de 65 anos, com renda per capita de até 1/4 do salário '
    'mínimo.',
    ['Art. 20. O benefício de prestação continuada é a garantia de [[um salário-mínimo mensal]] à pessoa com '
     'deficiência e ao idoso com [[65 (sessenta e cinco) anos ou mais]] que comprovem não possuir meios de prover a '
     'própria manutenção nem de tê-la provida por sua família.',
     '§ 1º Para os efeitos do disposto no caput, a família é composta pelo requerente, o cônjuge ou companheiro, os '
     'pais e, na ausência de um deles, a madrasta ou o padrasto, os irmãos solteiros, os filhos e enteados solteiros e '
     'os menores tutelados, [[desde que vivam sob o mesmo teto]].',
     '§ 2º Para efeito de concessão do benefício de prestação continuada, considera-se pessoa com deficiência aquela '
     'que tem [[impedimento de longo prazo]] de natureza física, mental, intelectual ou sensorial, o qual, em '
     'interação com uma ou mais barreiras, pode obstruir sua participação plena e efetiva na sociedade em igualdade de '
     'condições com as demais pessoas.',
     '§ 3º Observados os demais critérios de elegibilidade definidos nesta Lei, terão direito ao benefício financeiro '
     'de que trata o caput deste artigo a pessoa com deficiência ou a pessoa idosa com renda familiar mensal per '
     'capita [[igual ou inferior a 1/4 (um quarto) do salário-mínimo]].',
     '§ 10. Considera-se impedimento de longo prazo, para os fins do § 2º deste artigo, aquele que produza efeitos '
     'pelo [[prazo mínimo de 2 (dois) anos]].'],
    [('O benefício de prestação continuada garante um salário mínimo mensal à pessoa com deficiência e ao idoso com 65 '
      'anos ou mais que comprovem não possuir meios de prover a própria manutenção nem de tê-la provida por sua '
      'família.',
      True,
      'Correto. Art. 20, caput, da Lei nº 8.742/1993.'),
     ('O BPC é devido ao idoso com 60 anos ou mais que não possua meios de prover a própria manutenção.',
      False,
      'Errado. A idade é de 65 anos ou mais (art. 20, caput).'),
     ('Para o BPC, considera-se impedimento de longo prazo aquele que produza efeitos pelo prazo mínimo de 2 anos.',
      True,
      'Correto. Art. 20, § 10.'),
     ('Tem direito ao BPC a pessoa com deficiência ou idosa cuja renda familiar mensal per capita seja igual ou '
      'inferior a 1/2 salário mínimo.',
      False,
      'Errado. O § 3º fixa renda per capita igual ou inferior a 1/4 do salário mínimo. O regulamento pode ampliar até '
      '1/2 só nas hipóteses do § 11-A.'),
     ('Para o BPC, a família é composta pelo requerente, o cônjuge ou companheiro, os pais e, na ausência de um deles, '
      'a madrasta ou o padrasto, os irmãos solteiros, os filhos e enteados solteiros e os menores tutelados, desde que '
      'vivam sob o mesmo teto.',
      True,
      'Correto. Art. 20, § 1º.')]),
   ('Art. 21',
    'media',
    'Revisão do BPC a cada 2 anos.',
    ['Art. 21. O benefício de prestação continuada deve ser revisto [[a cada 2 (dois) anos]] para avaliação da '
     'continuidade das condições que lhe deram origem.',
     '§ 1º O pagamento do benefício cessa no momento em que forem superadas as condições referidas no caput, [[ou em '
     'caso de morte do beneficiário]].'],
    [('O benefício de prestação continuada deve ser revisto a cada 2 anos para avaliação da continuidade das condições '
      'que lhe deram origem.',
      True,
      'Correto. Art. 21, caput.'),
     ('O BPC deve ser revisto anualmente para avaliação da continuidade das condições que lhe deram origem.',
      False,
      'Errado. A revisão é a cada 2 anos (art. 21).')])]),
 ('Lei nº 8.212/1991 · Custeio',
  'https://www.planalto.gov.br/ccivil_03/leis/l8212cons.htm',
  [('Art. 21',
    'media',
    'Alíquotas do contribuinte individual e do facultativo: 20%, ou 11% e 5% no plano simplificado.',
    ['Art. 21. A alíquota de contribuição dos segurados contribuinte individual e facultativo será de [[vinte por '
     'cento]] sobre o respectivo salário-de-contribuição.',
     '§ 2º No caso de opção pela exclusão do direito ao benefício de aposentadoria por tempo de contribuição, a '
     'alíquota de contribuição incidente sobre o limite mínimo mensal do salário de contribuição será de:',
     'I - [[11% (onze por cento)]], no caso do segurado contribuinte individual, ressalvado o disposto no inciso II, '
     'que trabalhe por conta própria, sem relação de trabalho com empresa ou equiparado e do segurado facultativo, '
     'observado o disposto na alínea b do inciso II deste parágrafo;',
     'II - [[5% (cinco por cento)]]:',
     'a) no caso do [[microempreendedor individual]], de que trata o art. 18-A da Lei Complementar nº 123, de 14 de '
     'dezembro de 2006; e',
     'b) do segurado facultativo sem renda própria que se dedique exclusivamente ao trabalho doméstico no âmbito de '
     'sua residência, desde que pertencente a [[família de baixa renda]].'],
    [('A alíquota de contribuição dos segurados contribuinte individual e facultativo é de vinte por cento sobre o '
      'respectivo salário de contribuição.',
      True,
      'Correto. Art. 21, caput, da Lei nº 8.212/1991.'),
     ('O microempreendedor individual que opta pela exclusão da aposentadoria por tempo de contribuição contribui com '
      '11% sobre o limite mínimo do salário de contribuição.',
      False,
      'Errado. Para o MEI a alíquota é de 5% (art. 21, § 2º, II, a). Os 11% são do contribuinte individual que '
      'trabalha por conta própria e do facultativo (inciso I).'),
     ('O segurado facultativo sem renda própria que se dedica exclusivamente ao trabalho doméstico em sua residência, '
      'de família de baixa renda, pode contribuir com 5% sobre o limite mínimo mensal do salário de contribuição.',
      True,
      'Correto. Art. 21, § 2º, II, b.')]),
   ('Art. 30',
    'media',
    'Contribuinte individual e facultativo recolhem até o dia 15 do mês seguinte.',
    ['Art. 30. A arrecadação e o recolhimento das contribuições ou de outras importâncias devidas à Seguridade Social '
     'obedecem às seguintes normas:',
     'II - os segurados contribuinte individual e facultativo estão obrigados a recolher sua contribuição [[por '
     'iniciativa própria]], [[até o dia quinze do mês seguinte ao da competência]];'],
    [('Os segurados contribuinte individual e facultativo estão obrigados a recolher sua contribuição por iniciativa '
      'própria, até o dia quinze do mês seguinte ao da competência.',
      True,
      'Correto. Art. 30, II, da Lei nº 8.212/1991.'),
     ('O contribuinte individual deve recolher sua contribuição até o dia vinte do mês seguinte ao da competência.',
      False,
      'Errado. O prazo do art. 30, II, é até o dia quinze.')])]),
 ('Lei nº 8.112/1990 · Servidores federais',
  'https://www.planalto.gov.br/ccivil_03/leis/l8112cons.htm',
  [('Art. 8º',
    'media',
    'Formas de provimento. Ascensão e transferência foram revogadas.',
    ['Art. 8º São formas de provimento de cargo público:',
     'I - [[nomeação]];',
     'II - [[promoção]];',
     'V - [[readaptação]];',
     'VI - [[reversão]];',
     'VII - [[aproveitamento]];',
     'VIII - [[reintegração]];',
     'IX - [[recondução]].'],
    [('São formas de provimento de cargo público a nomeação, a promoção, a readaptação, a reversão, o aproveitamento, '
      'a reintegração e a recondução.',
      True,
      'Correto. Art. 8º da Lei nº 8.112/1990, sem os incisos revogados.'),
     ('A transferência ainda é forma de provimento de cargo público prevista na Lei nº 8.112/1990.',
      False,
      'Errado. A transferência (e a ascensão) foram revogadas. Restam os sete incisos do art. 8º.')]),
   ('Art. 13',
    'alta',
    'Posse: 30 dias da publicação do ato; só há posse na nomeação.',
    ['Art. 13. A posse dar-se-á pela assinatura do respectivo termo, no qual deverão constar as atribuições, os '
     'deveres, as responsabilidades e os direitos inerentes ao cargo ocupado, que não poderão ser alterados '
     'unilateralmente, por qualquer das partes, ressalvados os atos de ofício previstos em lei.',
     '§ 1º A posse ocorrerá [[no prazo de trinta dias contados da publicação do ato de provimento]].',
     '§ 3º A posse poderá dar-se [[mediante procuração específica]].',
     '§ 4º [[Só haverá posse nos casos de provimento de cargo por nomeação]].',
     '§ 6º Será [[tornado sem efeito]] o ato de provimento se a posse não ocorrer no prazo previsto no § 1º deste '
     'artigo.'],
    [('A posse ocorrerá no prazo de trinta dias contados da publicação do ato de provimento.',
      True,
      'Correto. Art. 13, § 1º.'),
     ('A posse não pode se dar mediante procuração, por ser ato personalíssimo.',
      False,
      'Errado. A posse pode dar-se mediante procuração específica (art. 13, § 3º).'),
     ('Haverá posse em todas as formas de provimento de cargo público.',
      False,
      'Errado. Só haverá posse nos casos de provimento por nomeação (art. 13, § 4º).')]),
   ('Art. 15',
    'alta',
    'Exercício: 15 dias contados da posse.',
    ['Art. 15. Exercício é o efetivo desempenho das atribuições do cargo público ou da função de confiança.',
     '§ 1º [[É de quinze dias]] o prazo para o servidor empossado em cargo público entrar em exercício, [[contados da '
     'data da posse]].',
     '§ 2º O servidor [[será exonerado do cargo]] ou será tornado sem efeito o ato de sua designação para função de '
     'confiança, se não entrar em exercício nos prazos previstos neste artigo, observado o disposto no art. 18.'],
    [('É de quinze dias o prazo para o servidor empossado em cargo público entrar em exercício, contados da data da '
      'posse.',
      True,
      'Correto. Art. 15, § 1º.'),
     ('É de trinta dias o prazo para o servidor empossado entrar em exercício, contados da publicação do ato de '
      'provimento.',
      False,
      'Errado. São quinze dias, contados da data da posse (art. 15, § 1º).')]),
   ('Art. 127',
    'alta',
    'As seis penalidades disciplinares. Exoneração não é penalidade.',
    ['Art. 127. São penalidades disciplinares:',
     'I - [[advertência]];',
     'II - [[suspensão]];',
     'III - [[demissão]];',
     'IV - [[cassação de aposentadoria ou disponibilidade]];',
     'V - [[destituição de cargo em comissão]];',
     'VI - [[destituição de função comissionada]].'],
    [('São penalidades disciplinares a advertência, a suspensão, a demissão, a cassação de aposentadoria ou '
      'disponibilidade, a destituição de cargo em comissão e a destituição de função comissionada.',
      True,
      'Correto. Art. 127.'),
     ('A exoneração de ofício está entre as penalidades disciplinares do art. 127 da Lei nº 8.112/1990.',
      False,
      'Errado. A exoneração não tem caráter punitivo e não consta do art. 127.')]),
   ('Art. 130',
    'alta',
    'Suspensão: até 90 dias; pode virar multa de 50% por dia.',
    ['Art. 130. A suspensão será aplicada em caso de reincidência das faltas punidas com advertência e de violação das '
     'demais proibições que não tipifiquem infração sujeita a penalidade de demissão, [[não podendo exceder de 90 '
     '(noventa) dias]].',
     '§ 1º Será punido com [[suspensão de até 15 (quinze) dias]] o servidor que, injustificadamente, recusar-se a ser '
     'submetido a inspeção médica determinada pela autoridade competente, cessando os efeitos da penalidade uma vez '
     'cumprida a determinação.',
     '§ 2º Quando houver conveniência para o serviço, a penalidade de suspensão poderá ser convertida em multa, na '
     'base de [[50% (cinqüenta por cento) por dia]] de vencimento ou remuneração, ficando o servidor obrigado a '
     'permanecer em serviço.'],
    [('A suspensão não pode exceder 90 dias.', True, 'Correto. Art. 130, caput.'),
     ('Quando houver conveniência para o serviço, a suspensão poderá ser convertida em multa de 30% por dia de '
      'vencimento, e o servidor fica dispensado do serviço.',
      False,
      'Errado. A multa é de 50% por dia de vencimento ou remuneração, e o servidor fica obrigado a permanecer em '
      'serviço (art. 130, § 2º).'),
     ('Será punido com suspensão de até 15 dias o servidor que, injustificadamente, recusar-se a ser submetido a '
      'inspeção médica determinada pela autoridade competente.',
      True,
      'Correto. Art. 130, § 1º.')]),
   ('Art. 142',
    'alta',
    'Prescrição disciplinar: 5 anos, 2 anos e 180 dias, contados de quando o fato se tornou conhecido.',
    ['Art. 142. A ação disciplinar prescreverá:',
     'I - [[em 5 (cinco) anos]], quanto às infrações puníveis com demissão, cassação de aposentadoria ou '
     'disponibilidade e destituição de cargo em comissão;',
     'II - [[em 2 (dois) anos, quanto à suspensão]];',
     'III - [[em 180 (cento e oitenta) dias, quanto à advertência]].',
     '§ 1º O prazo de prescrição começa a correr [[da data em que o fato se tornou conhecido]].',
     '§ 3º A abertura de sindicância ou a instauração de processo disciplinar [[interrompe a prescrição]], até a '
     'decisão final proferida por autoridade competente.'],
    [('A ação disciplinar prescreve em 180 dias quanto à advertência.', True, 'Correto. Art. 142, III.'),
     ('A ação disciplinar prescreve em 5 anos quanto à suspensão.',
      False,
      'Errado. Quanto à suspensão, prescreve em 2 anos (art. 142, II). Os 5 anos valem para demissão, cassação e '
      'destituição de cargo em comissão.'),
     ('O prazo de prescrição da ação disciplinar começa a correr da data em que o fato foi praticado.',
      False,
      'Errado. Começa a correr da data em que o fato se tornou conhecido (art. 142, § 1º).')]),
   ('Art. 145',
    'alta',
    'Resultados possíveis da sindicância e prazo de 30 dias.',
    ['Art. 145. Da sindicância poderá resultar:',
     'I - arquivamento do processo;',
     'II - aplicação de penalidade de [[advertência ou suspensão de até 30 (trinta) dias]];',
     'III - instauração de processo disciplinar.',
     'Parágrafo único. O prazo para conclusão da sindicância [[não excederá 30 (trinta) dias]], podendo ser '
     '[[prorrogado por igual período]], a critério da autoridade superior.'],
    [('Da sindicância pode resultar a aplicação de penalidade de advertência ou suspensão de até 30 dias.',
      True,
      'Correto. Art. 145, II.'),
     ('O prazo para conclusão da sindicância não excederá 60 dias, prorrogável por igual período.',
      False,
      'Errado. São 30 dias, prorrogáveis por igual período (art. 145, parágrafo único).')]),
   ('Art. 149',
    'media',
    'Comissão do PAD: três servidores estáveis.',
    ['Art. 149. O processo disciplinar será conduzido por comissão composta de [[três servidores estáveis]] designados '
     'pela autoridade competente, observado o disposto no § 3º do art. 143, que indicará, dentre eles, o seu '
     'presidente, que deverá ser ocupante de cargo efetivo superior ou de mesmo nível, ou ter nível de escolaridade '
     'igual ou superior ao do indiciado.'],
    [('O processo disciplinar será conduzido por comissão composta de três servidores estáveis designados pela '
      'autoridade competente.',
      True,
      'Correto. Art. 149, caput.'),
     ('O processo disciplinar será conduzido por comissão de dois servidores efetivos, ainda que em estágio '
      'probatório.',
      False,
      'Errado. São três servidores estáveis (art. 149).')]),
   ('Art. 152',
    'alta',
    'Prazo do PAD: 60 dias, prorrogáveis por igual prazo.',
    ['Art. 152. O prazo para a conclusão do processo disciplinar [[não excederá 60 (sessenta) dias]], contados [[da '
     'data de publicação do ato que constituir a comissão]], admitida a sua [[prorrogação por igual prazo]], quando as '
     'circunstâncias o exigirem.'],
    [('O prazo para a conclusão do processo disciplinar não excederá 60 dias, contados da publicação do ato que '
      'constituir a comissão, admitida a prorrogação por igual prazo.',
      True,
      'Correto. Art. 152, caput.'),
     ('O prazo para a conclusão do processo disciplinar não excederá 90 dias, improrrogáveis.',
      False,
      'Errado. São 60 dias, prorrogáveis por igual prazo (art. 152).')])]),
 ('Lei nº 9.784/1999 · Processo administrativo',
  'https://www.planalto.gov.br/ccivil_03/leis/l9784.htm',
  [('Art. 13',
    'alta',
    'O que não pode ser delegado: atos normativos, decisão de recursos e competência exclusiva.',
    ['Art. 13. Não podem ser objeto de delegação:',
     'I - [[a edição de atos de caráter normativo]];',
     'II - [[a decisão de recursos administrativos]];',
     'III - [[as matérias de competência exclusiva]] do órgão ou autoridade.'],
    [('Não podem ser objeto de delegação a edição de atos de caráter normativo, a decisão de recursos administrativos '
      'e as matérias de competência exclusiva do órgão ou autoridade.',
      True,
      'Correto. Art. 13 da Lei nº 9.784/1999.'),
     ('A decisão de recursos administrativos pode ser delegada, desde que por ato publicado no meio oficial.',
      False,
      'Errado. A decisão de recursos administrativos não pode ser delegada (art. 13, II).')]),
   ('Art. 54',
    'alta',
    'Regra geral: a administração tem 5 anos para anular atos favoráveis, salvo má-fé.',
    ['Art. 54. O direito da Administração de anular os atos administrativos de que decorram efeitos favoráveis para os '
     'destinatários [[decai em cinco anos]], contados da data em que foram praticados, [[salvo comprovada má-fé]].',
     '§ 1º No caso de efeitos patrimoniais contínuos, o prazo de decadência contar-se-á [[da percepção do primeiro '
     'pagamento]].'],
    [('O direito da Administração de anular os atos administrativos de que decorram efeitos favoráveis para os '
      'destinatários decai em cinco anos, contados da data em que foram praticados, salvo comprovada má-fé.',
      True,
      'Correto. Art. 54, caput.'),
     ('No caso de efeitos patrimoniais contínuos, o prazo de decadência para anular o ato conta-se da data da sua '
      'publicação.',
      False,
      'Errado. Conta-se da percepção do primeiro pagamento (art. 54, § 1º).')]),
   ('Art. 56',
    'alta',
    'Recurso: legalidade e mérito; vai primeiro à autoridade que decidiu, que pode reconsiderar em 5 dias.',
    ['Art. 56. Das decisões administrativas cabe recurso, em face de [[razões de legalidade e de mérito]].',
     '§ 1º O recurso será [[dirigido à autoridade que proferiu a decisão]], a qual, se não a reconsiderar [[no prazo '
     'de cinco dias]], o encaminhará à autoridade superior.',
     '§ 2º Salvo exigência legal, a interposição de recurso administrativo [[independe de caução]].'],
    [('Das decisões administrativas cabe recurso, em face de razões de legalidade e de mérito.',
      True,
      'Correto. Art. 56, caput.'),
     ('O recurso administrativo é dirigido diretamente à autoridade superior à que proferiu a decisão.',
      False,
      'Errado. É dirigido à autoridade que proferiu a decisão, que, se não a reconsiderar em cinco dias, o encaminha à '
      'superior (art. 56, § 1º).'),
     ('Salvo exigência legal, a interposição de recurso administrativo independe de caução.',
      True,
      'Correto. Art. 56, § 2º.')]),
   ('Art. 57',
    'media',
    'No máximo três instâncias.',
    ['Art. 57. O recurso administrativo tramitará [[no máximo por três instâncias administrativas]], salvo disposição '
     'legal diversa.'],
    [('O recurso administrativo tramitará no máximo por três instâncias administrativas, salvo disposição legal '
      'diversa.',
      True,
      'Correto. Art. 57.'),
     ('O recurso administrativo tramitará no máximo por duas instâncias administrativas.',
      False,
      'Errado. São no máximo três instâncias (art. 57).')]),
   ('Art. 59',
    'alta',
    'Prazo de 10 dias para recorrer e 30 dias para decidir.',
    ['Art. 59. Salvo disposição legal específica, [[é de dez dias o prazo para interposição de recurso]] '
     'administrativo, contado a partir da ciência ou divulgação oficial da decisão recorrida.',
     '§ 1º Quando a lei não fixar prazo diferente, o recurso administrativo deverá ser decidido [[no prazo máximo de '
     'trinta dias]], a partir do recebimento dos autos pelo órgão competente.',
     '§ 2º O prazo mencionado no parágrafo anterior poderá ser [[prorrogado por igual período]], ante justificativa '
     'explícita.'],
    [('Salvo disposição legal específica, é de dez dias o prazo para interposição de recurso administrativo, contado a '
      'partir da ciência ou divulgação oficial da decisão.',
      True,
      'Correto. Art. 59, caput.'),
     ('Quando a lei não fixar prazo diferente, o recurso administrativo deverá ser decidido no prazo máximo de quinze '
      'dias.',
      False,
      'Errado. O prazo é de trinta dias, a partir do recebimento dos autos, prorrogável por igual período com '
      'justificativa (art. 59, §§ 1º e 2º).')])])]
