# Texto VIGENTE e literal dos artigos da lei seca, extraído com ferramentas/leis.py das capturas do
# Planalto no repositório público Licitei/leis (CTN capturado em 4/11/2026; CF conferida em 20/12/2026).
# Trechos entre [[ ]] aparecem grifados no app. Não altere uma palavra do texto da lei.
TEXTOS = {'113': ['Art. 113. A obrigação tributária é [[principal ou acessória]].',
         '§ 1º A obrigação principal [[surge com a ocorrência do fato gerador]], tem por objeto o pagamento de tributo '
         'ou penalidade pecuniária e extingue-se juntamente com o crédito dela decorrente.',
         '§ 2º A obrigação acessória [[decorre da legislação tributária]] e tem por objeto as prestações, positivas ou '
         'negativas, nela previstas no interêsse da arrecadação ou da fiscalização dos tributos.',
         '§ 3º A obrigação acessória, pelo simples fato da sua inobservância, [[converte-se em obrigação principal '
         'relativamente à penalidade pecuniária]].'],
 '113-A': ['Art. 113-A. As penalidades cominadas pela legislação em razão do descumprimento de obrigações tributárias '
           'principais e acessórias deverão observar o princípio da [[razoabilidade]] e guardar relação de '
           'proporcionalidade com a infração praticada pelo sujeito passivo.',
           '§ 1º A multa cominada pela legislação em razão do disposto no caput deste artigo, exceto as multas '
           'isoladas desvinculadas de valor de crédito ou tributo, não poderá exceder os seguintes percentuais '
           'calculados sobre o valor do próprio tributo lançado ou do crédito cuja fiscalização tiver sido afetada '
           'pela desconformidade ou pelo atraso na prestação das informações pelo sujeito passivo:',
           'I – [[75% (setenta e cinco por cento)]];',
           'II – [[100% (cem por cento)]] nos casos em que se verifique a prática dolosa de fraude, sonegação ou '
           'conluio pelo sujeito passivo; e',
           'III – [[150% (cento e cinquenta por cento)]] nos casos em que se verifique a reincidência do sujeito '
           'passivo.'],
 '121': ['Art. 121. Sujeito passivo da obrigação principal é a pessoa obrigada ao pagamento de tributo ou penalidade '
         'pecuniária.',
         'Parágrafo único. O sujeito passivo da obrigação principal diz-se:',
         'I - contribuinte, quando tenha [[relação pessoal e direta]] com a situação que constitua o respectivo fato '
         'gerador;',
         'II - responsável, quando, sem revestir a condição de contribuinte, sua obrigação [[decorra de disposição '
         'expressa de lei]].'],
 '135': ['Art. 135. São [[pessoalmente responsáveis]] pelos créditos correspondentes a obrigações tributárias '
         'resultantes de atos praticados com [[excesso de podêres ou infração de lei, contrato social ou estatutos]]:',
         'I - as pessoas referidas no artigo anterior;',
         'II - os mandatários, prepostos e empregados;',
         'III - [[os diretores, gerentes ou representantes de pessoas jurídicas de direito privado]].'],
 '138': ['Art. 138. A responsabilidade é excluída, [[inclusive em relação à multa de mora]], pela denúncia espontânea '
         'da infração, acompanhada, se for o caso, do pagamento do tributo devido e dos [[juros de mora]], ou do '
         'depósito da importância arbitrada pela autoridade administrativa, quando o montante do tributo dependa de '
         'apuração.',
         'Parágrafo único. Não se considera espontânea a denúncia apresentada [[após o início de qualquer procedimento '
         'administrativo ou medida de fiscalização]], relacionados com a infração.'],
 '151': ['Art. 151. Suspendem a exigibilidade do crédito tributário:',
         'I - [[moratória]];',
         'II - o [[depósito do seu montante integral]];',
         'III – as impugnações, os recursos e a manifestação de inconformidade, nos termos das leis reguladoras do '
         'processo tributário administrativo;',
         'IV - a concessão de medida liminar em mandado de segurança.',
         'V – a concessão de medida liminar ou de tutela provisória, em outras espécies de ação judicial;',
         'VI – o [[parcelamento]].',
         'VII – a instituição da [[arbitragem especial tributária e aduaneira]], nos termos da legislação específica;',
         'VIII – a [[proposta de transação aceita]] pela administração, nos termos da legislação específica;',
         'IX – o acordo decorrente de mediação, até a sua eventual dissolução, nos termos da legislação específica;',
         'X – a aceitação, pelo credor, nos termos da regulamentação estabelecida pelos órgãos de cobrança judicial '
         'dos créditos tributários, de apólice de seguro garantia ou de carta de fiança bancária oferecidas em '
         'execução fiscal, inclusive quando convencionadas por meio de negócio jurídico processual, enquanto estiverem '
         'em conformidade com as normas que regem sua aceitação e enquanto não caracterizada hipótese de sinistro.',
         '§ 1º O disposto neste artigo [[não dispensa o cumprimento das obrigações assessórios]] dependentes da '
         'obrigação principal cujo crédito seja suspenso, ou dela conseqüentes.',
         '§ 2º É vedada a exigência de caução ou garantia de depósito para apresentação de impugnações, recursos ou '
         'pedidos, nos termos do inciso III do caput deste artigo.'],
 '156': ['Art. 156. Extinguem o crédito tributário:',
         'I - o pagamento;',
         'II - [[a compensação]];',
         'III - [[a transação]];',
         'IV - [[remissão]];',
         'V - [[a prescrição e a decadência]];',
         'VI - [[a conversão de depósito em renda]];',
         'VII - o pagamento antecipado e a homologação do lançamento nos termos do disposto no artigo 150 e seus §§ 1º '
         'e 4º;',
         'VIII - a consignação em pagamento, nos termos do disposto no § 2º do artigo 164;',
         'IX - a decisão administrativa irreformável, assim entendida a definitiva na órbita administrativa, que não '
         'mais possa ser objeto de ação anulatória;',
         'X - a decisão judicial passada em julgado.',
         'XI – [[a dação em pagamento em bens imóveis]], na forma e condições estabelecidas em lei.',
         'XII – a sentença arbitral, proferida no âmbito da arbitragem especial tributária e aduaneira, favorável ao '
         'sujeito passivo transitada em julgado;',
         'XIII – o cumprimento do acordo de mediação.',
         'Parágrafo único. A lei disporá quanto aos efeitos da extinção total ou parcial do crédito sôbre a ulterior '
         'verificação da irregularidade da sua constituição, observado o disposto nos artigos 144 e 149.'],
 '173': ['Art. 173. O direito de a Fazenda Pública constituir o crédito tributário extingue-se após [[5 (cinco) '
         'anos]], contados:',
         'I - [[do primeiro dia do exercício seguinte]] àquele em que o lançamento poderia ter sido efetuado;',
         'II - da data em que se tornar definitiva a decisão que houver [[anulado, por vício formal]], o lançamento '
         'anteriormente efetuado.',
         'Parágrafo único. O direito a que se refere êste artigo extingue-se definitivamente com o decurso do prazo '
         'nêle previsto, contado da data em que tenha sido iniciada a constituição do crédito tributário pela '
         'notificação, ao sujeito passivo, de qualquer medida preparatória indispensável ao lançamento.'],
 '174': ['Art. 174. A ação para a cobrança do crédito tributário [[prescreve em cinco anos]], contados da data da sua '
         '[[constituição definitiva]].',
         '§ 1º A prescrição se interrompe:',
         'I – pelo [[despacho do juiz que ordenar a citação em execução fiscal]];',
         'II – pelo [[protesto extrajudicial da certidão de dívida ativa]] ou pelo protesto judicial;',
         'III - por qualquer ato judicial que constitua em mora o devedor;',
         'IV - por qualquer ato inequívoco ainda que extrajudicial, que importe em reconhecimento do débito pelo '
         'devedor.',
         'V – pela instauração do procedimento de mediação, nos termos da legislação específica;',
         'VI – pela instituição da arbitragem especial tributária e aduaneira, retroagindo à data do requerimento de '
         'submissão da controvérsia à arbitragem;',
         'VII – pela sentença de extinção da execução fiscal nos casos de não localização do executado ou de bens '
         'passíveis de constrição, desde que a prescrição intercorrente ainda não se tenha iniciado;',
         'VIII – pela informação do crédito na falência ou liquidação extrajudicial do sujeito passivo, e ficará o '
         'prazo suspenso até o encerramento do processo, nos termos da legislação específica;',
         'IX – pelo ato inicial da execução fiscal extrajudicial, nos termos da legislação específica.',
         '§ 3º A prescrição interrompida recomeça a correr da data do ato que a interrompeu, ou do último ato do '
         'processo judicial ou extrajudicial para a interromper.'],
 '175': ['Art. 175. Excluem o crédito tributário:',
         'I - [[a isenção]];',
         'II - [[a anistia]].',
         'Parágrafo único. a exclusão do crédito tributário [[não dispensa o cumprimento das obrigações acessórias]] '
         'dependentes da obrigação principal cujo crédito seja excluído, ou dela conseqüentes.'],
 '198': ['Art. 198. Sem prejuízo do disposto na legislação criminal, [[é vedada a divulgação]], por parte da Fazenda '
         'Pública ou de seus servidores, de informação obtida em razão do ofício sobre a situação econômica ou '
         'financeira do sujeito passivo ou de terceiros e sobre a natureza e o estado de seus negócios ou atividades.',
         '§ 1º Excetuam-se do disposto neste artigo, além dos casos previstos no art. 199, os seguintes:',
         'I – [[requisição de autoridade judiciária]] no interesse da justiça;',
         'II – solicitações de autoridade administrativa no interesse da Administração Pública, desde que seja '
         'comprovada a instauração regular de processo administrativo, no órgão ou na entidade respectiva, com o '
         'objetivo de investigar o sujeito passivo a que se refere a informação, por prática de infração '
         'administrativa.',
         '§ 3º Não [[é vedada a divulgação]] de informações relativas a:',
         'I – [[representações fiscais para fins penais]];',
         'II – [[inscrições na Dívida Ativa]] da Fazenda Pública;',
         'III - [[parcelamento ou moratória]]; e',
         'IV - incentivo, renúncia, benefício ou imunidade de natureza tributária cujo beneficiário seja pessoa '
         'jurídica.'],
 '3': ['Art. 3º Tributo é toda prestação pecuniária [[compulsória]], em moeda ou cujo valor nela se possa exprimir, '
       '[[que não constitua sanção de ato ilícito]], [[instituída em lei]] e cobrada mediante atividade administrativa '
       '[[plenamente vinculada]].'],
 'cf150': ['Art. 150. Sem prejuízo de outras garantias asseguradas ao contribuinte, é vedado à União, aos Estados, ao '
           'Distrito Federal e aos Municípios:',
           'I - exigir ou aumentar tributo [[sem lei que o estabeleça]];',
           'II - instituir tratamento desigual entre contribuintes que se encontrem em situação equivalente, proibida '
           'qualquer distinção em razão de ocupação profissional ou função por eles exercida, independentemente da '
           'denominação jurídica dos rendimentos, títulos ou direitos;',
           'III - cobrar tributos:',
           'a) em relação a fatos geradores ocorridos antes do início da vigência da lei que os houver instituído ou '
           'aumentado;',
           'b) [[no mesmo exercício financeiro]] em que haja sido publicada a lei que os instituiu ou aumentou;',
           'c) [[antes de decorridos noventa dias]] da data em que haja sido publicada a lei que os instituiu ou '
           'aumentou, observado o disposto na alínea b;',
           'IV - utilizar tributo com [[efeito de confisco]];',
           'V - estabelecer limitações ao tráfego de pessoas ou bens por meio de tributos interestaduais ou '
           'intermunicipais, ressalvada a cobrança de pedágio pela utilização de vias conservadas pelo poder público;',
           'VI - instituir impostos sobre:',
           'a) [[patrimônio, renda ou serviços, uns dos outros]];',
           'b) entidades religiosas e [[templos de qualquer culto]], inclusive suas organizações assistenciais e '
           'beneficentes;',
           'c) patrimônio, renda ou serviços dos partidos políticos, inclusive suas fundações, das entidades sindicais '
           'dos trabalhadores, das instituições de educação e de assistência social, sem fins lucrativos, atendidos os '
           'requisitos da lei;',
           'd) [[livros, jornais, periódicos e o papel destinado a sua impressão]];',
           'e) fonogramas e videofonogramas musicais produzidos no Brasil contendo obras musicais ou literomusicais de '
           'autores brasileiros e/ou obras em geral interpretadas por artistas brasileiros bem como os suportes '
           'materiais ou arquivos digitais que os contenham, salvo na etapa de replicação industrial de mídias ópticas '
           'de leitura a laser.',
           '§ 1º A vedação do inciso III, b, não se aplica aos tributos previstos nos arts. 148, I, [[153, I, II, IV e '
           'V]]; e 154, II; e a vedação do inciso III, c, não se aplica aos tributos previstos nos arts. 148, I, '
           '[[153, I, II, III e V]]; e 154, II, nem à fixação da base de cálculo dos impostos previstos nos arts. 155, '
           'III, e 156, I.']}
