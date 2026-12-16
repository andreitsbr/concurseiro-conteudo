# Conhecimentos básicos — INSS, Técnico do Seguro Social (base: Edital nº 1/2022, Cebraspe).
# Cada assunto: (nome, [parágrafos do texto de estudo], [(afirmação, certo?, explicação), ...])
# IMPORTANTE: novas questões entram SEMPRE no fim da lista do assunto, para não mudar os ids.

MATERIAS = [
("Língua Portuguesa", [

("Compreensão e tipologia textual", [
 "Compreender é identificar o que o texto diz de forma explícita. Interpretar é tirar conclusões a partir do que está escrito, sem extrapolar (acrescentar ideias que o texto não sustenta), reduzir (ignorar partes relevantes) ou contradizer o autor.",
 "Tipos textuais: narrativo (conta fatos em sequência, com personagens, tempo e espaço), descritivo (caracteriza seres e lugares), dissertativo-argumentativo (defende um ponto de vista com argumentos), expositivo (explica um tema sem defender opinião) e injuntivo (orienta o leitor a agir, como manuais e receitas).",
 "Na Cebraspe, desconfie de afirmações absolutas (sempre, nunca, somente) que o texto não autoriza e de paráfrases que mudam o sentido original."
], [
 ("Um manual de instruções que orienta o leitor a executar procedimentos é exemplo de texto injuntivo.", True, "Correto. O texto injuntivo (ou instrucional) orienta o leitor a agir."),
 ("Interpretar um texto corretamente permite acrescentar ideias que o autor não mencionou, desde que sejam verdadeiras.", False, "Errado. Acrescentar ideias não autorizadas pelo texto é extrapolação, um erro de interpretação."),
 ("O texto dissertativo-argumentativo caracteriza-se pela defesa de um ponto de vista por meio de argumentos.", True, "Correto. Essa é a marca do texto argumentativo."),
 ("O texto expositivo tem como objetivo principal convencer o leitor de uma opinião.", False, "Errado. O expositivo explica um tema; quem busca convencer é o texto argumentativo."),
]),

("Ortografia e acentuação", [
 "Acentuação: oxítonas terminadas em a, e, o, em, ens são acentuadas (sofá, você, avô, também). Paroxítonas terminadas em l, n, r, x, ps, i, us, um, ão, ditongo são acentuadas (fácil, hífen, caráter, órgão). Todas as proparoxítonas são acentuadas.",
 "Pelo Acordo Ortográfico, perderam o acento os ditongos abertos ei e oi nas paroxítonas (ideia, assembleia, heroico) e as palavras com oo e ee (voo, leem, creem). O trema foi abolido, exceto em nomes estrangeiros.",
 "Porquês: por que (perguntas e = pelo qual), por quê (fim de frase), porque (explicação, = pois) e porquê (substantivo, = o motivo).",
 "Mal × mau: mal é o contrário de bem; mau é o contrário de bom. A fim de indica finalidade; afim significa semelhante."
], [
 ("Após o Acordo Ortográfico, as palavras \"ideia\" e \"assembleia\" deixaram de ser acentuadas.", True, "Correto. Caiu o acento dos ditongos abertos ei nas paroxítonas."),
 ("A palavra \"herói\" perdeu o acento com o Acordo Ortográfico, assim como \"heroico\".", False, "Errado. \"Herói\" é oxítona e mantém o acento. Só as paroxítonas (heroico) perderam."),
 ("Na frase \"O segurado não compareceu porque estava internado\", o termo \"porque\" introduz uma explicação e está corretamente grafado.", True, "Correto. \"Porque\" (junto e sem acento) equivale a \"pois\"."),
 ("Em \"O servidor agiu de mau modo\", a palavra \"mau\" deveria ser substituída por \"mal\".", False, "Errado. \"Mau\" é adjetivo e acompanha o substantivo \"modo\" (o contrário de \"bom modo\")."),
]),

("Concordância verbal e nominal", [
 "O verbo concorda com o sujeito em número e pessoa. Sujeito composto anteposto leva o verbo ao plural. Com núcleos ligados por \"ou\" com ideia de exclusão, o verbo pode ficar no singular.",
 "O verbo \"haver\" no sentido de existir ou ocorrer e o verbo \"fazer\" indicando tempo decorrido são impessoais e ficam no singular, inclusive em locuções verbais (deve haver, vai fazer).",
 "Com a partícula apassivadora (verbo transitivo direto + se), o verbo concorda com o sujeito: \"Concederam-se os benefícios\". Com verbo que exige preposição, o \"se\" indetermina o sujeito e o verbo fica no singular: \"Precisa-se de servidores\".",
 "Concordância nominal: o adjetivo concorda com o substantivo. \"Anexo\", \"incluso\", \"obrigado\" e \"mesmo\" variam (as cópias anexas). \"Menos\" e \"alerta\" não variam. \"É proibido entrada\", mas \"É proibida a entrada\" (com artigo, há concordância)."
], [
 ("Na frase \"Haviam muitos segurados aguardando atendimento\", a concordância verbal está correta.", False, "Errado. \"Haver\" no sentido de existir é impessoal: \"Havia muitos segurados\"."),
 ("Em \"Analisaram-se os requerimentos\", o verbo está corretamente no plural, pois concorda com o sujeito \"os requerimentos\".", True, "Correto. Há voz passiva sintética: os requerimentos foram analisados."),
 ("A frase \"Seguem anexo as cópias dos documentos\" está de acordo com a norma-padrão.", False, "Errado. \"Anexo\" é adjetivo e concorda com o substantivo: \"Seguem anexas as cópias\"."),
 ("Em \"Faz cinco anos que o benefício foi concedido\", o verbo \"fazer\" está corretamente empregado no singular.", True, "Correto. \"Fazer\" indicando tempo decorrido é impessoal."),
 ("Na frase \"Precisam-se de mais servidores no INSS\", a concordância está correta.", False, "Errado. Com verbo que exige preposição, o \"se\" indetermina o sujeito e o verbo fica no singular: \"Precisa-se de mais servidores\"."),
]),

("Regência e crase", [
 "Regência é a relação entre um termo e seu complemento. Exemplos cobrados: assistir (ver) pede \"a\"; assistir (ajudar) não pede preposição; aspirar (desejar) pede \"a\"; visar (ter como objetivo) pede \"a\"; obedecer pede \"a\"; preferir pede \"a\" (prefiro isto a aquilo); implicar (acarretar) não pede preposição; chegar e ir pedem \"a\" (cheguei ao INSS).",
 "Crase é a fusão da preposição \"a\" com o artigo \"a\". Ocorre quando a palavra regente exige \"a\" e a palavra seguinte é feminina e aceita artigo. Teste: troque por uma palavra masculina; se aparecer \"ao\", há crase.",
 "Não há crase antes de verbo, de palavra masculina, de pronomes pessoais e de tratamento (exceto senhora, senhorita, dona), em expressões com palavras repetidas (cara a cara) e antes de \"uma\" indeterminada.",
 "A crase é obrigatória em locuções adverbiais femininas (às vezes, à noite, à medida que) e antes de horas determinadas (às 10 horas)."
], [
 ("Na frase \"O segurado assistiu à audiência de conciliação\", o emprego do acento grave está correto.", True, "Correto. \"Assistir\" no sentido de ver pede \"a\", e \"audiência\" aceita artigo."),
 ("Em \"O atendimento começa à partir das 8 horas\", o acento grave está corretamente empregado.", False, "Errado. Não há crase antes de verbo (\"partir\"). O correto é \"a partir das 8 horas\"."),
 ("A frase \"A decisão implica em novos gastos\" segue a regência prevista na norma-padrão.", False, "Errado. \"Implicar\" no sentido de acarretar é transitivo direto: \"implica novos gastos\"."),
 ("Na frase \"O servidor dirigiu-se a Vossa Senhoria\", não deve ocorrer crase.", True, "Correto. Não há crase antes de pronomes de tratamento como Vossa Senhoria."),
 ("Em \"O programa visa à redução das filas\", o uso do acento grave é adequado.", True, "Correto. \"Visar\" no sentido de ter como objetivo pede a preposição \"a\"."),
]),

("Pontuação", [
 "Não se separa por vírgula o sujeito do verbo, nem o verbo de seus complementos, nem o nome de seu complemento.",
 "Usa-se vírgula para: isolar o vocativo, o aposto explicativo e expressões explicativas (isto é, ou seja, por exemplo); separar o adjunto adverbial deslocado (obrigatória se longo, facultativa se curto); separar orações coordenadas assindéticas e as introduzidas por mas, porém, contudo; isolar orações adjetivas explicativas.",
 "Oração adjetiva restritiva não leva vírgula: \"Os segurados que apresentaram documentos foram atendidos\" (só alguns). Com vírgulas, ela vira explicativa e muda o sentido: \"Os segurados, que apresentaram documentos, foram atendidos\" (todos apresentaram).",
 "Dois-pontos introduzem enumeração, explicação ou citação. Ponto e vírgula separa itens de enumeração e orações longas que já contêm vírgulas."
], [
 ("Na frase \"Os servidores do INSS, analisaram os processos\", a vírgula está corretamente empregada.", False, "Errado. Não se separa o sujeito (\"Os servidores do INSS\") do verbo (\"analisaram\")."),
 ("A inserção de vírgulas antes e depois da oração \"que trabalham no INSS\" em \"Os servidores que trabalham no INSS receberam treinamento\" alteraria o sentido do período.", True, "Correto. Sem vírgulas, a oração é restritiva (só alguns servidores); com vírgulas, passa a ser explicativa (todos os servidores trabalham no INSS)."),
 ("O vocativo deve ser isolado por vírgula.", True, "Correto. Exemplo: \"Senhor diretor, solicito providências\"."),
 ("Em \"Ontem o sistema ficou fora do ar\", a ausência de vírgula após \"Ontem\" constitui erro gramatical.", False, "Errado. Com adjunto adverbial curto deslocado, a vírgula é facultativa."),
]),

("Significação das palavras e reescrita", [
 "Sinônimos têm sentido semelhante; antônimos, sentido oposto. Parônimos são palavras parecidas na grafia e na pronúncia, mas com sentidos diferentes: ratificar (confirmar) × retificar (corrigir); eminente (ilustre) × iminente (prestes a acontecer); infringir (violar) × infligir (aplicar pena); deferir (conceder) × diferir (adiar ou divergir).",
 "Homônimos têm a mesma pronúncia ou grafia e sentidos diferentes: cessão (ato de ceder), sessão (reunião) e seção (divisão).",
 "Na reescrita de trechos, a Cebraspe pergunta se a nova versão mantém a correção gramatical e o sentido original. Avalie as duas coisas separadamente: uma reescrita pode estar correta e mudar o sentido.",
 "Conectivos: mas, porém, contudo, todavia, no entanto (adversidade); pois, porque, visto que (causa ou explicação); portanto, logo, por conseguinte (conclusão); embora, ainda que, mesmo que (concessão)."
], [
 ("O verbo \"deferir\" significa conceder, atender um pedido, enquanto \"diferir\" pode significar adiar.", True, "Correto. São parônimos: deferir um requerimento é atendê-lo."),
 ("\"O servidor retificou a informação\" significa que o servidor confirmou a informação.", False, "Errado. Retificar é corrigir. Confirmar é ratificar."),
 ("A substituição de \"porém\" por \"contudo\" em \"O pedido foi feito; porém, faltavam documentos\" mantém o sentido original.", True, "Correto. Ambas são conjunções adversativas."),
 ("A substituição de \"embora\" por \"porque\" em \"Embora tenha contribuído, não obteve o benefício\" mantém o sentido do período.", False, "Errado. \"Embora\" indica concessão; \"porque\" indica causa. O sentido muda."),
 ("A palavra \"sessão\" refere-se ao ato de ceder algo, como na cessão de direitos.", False, "Errado. O ato de ceder é \"cessão\". \"Sessão\" é reunião ou espetáculo."),
]),

("Redação oficial", [
 "A redação oficial segue o Manual de Redação da Presidência da República (3ª edição, 2018). Atributos: clareza, precisão, objetividade, concisão, coesão, coerência, impessoalidade, formalidade, padronização e uso da norma-padrão.",
 "A 3ª edição unificou as comunicações no padrão ofício: o aviso e o memorando deixaram de ser tipos distintos, e todos passaram a se chamar ofício.",
 "Pronomes de tratamento: Vossa Excelência para altas autoridades (Presidente, ministros, parlamentares, juízes); Vossa Senhoria para as demais autoridades e particulares. O vocativo \"Excelentíssimo Senhor\" é reservado aos chefes de Poder. Foram abolidos \"Digníssimo\" e \"Ilustríssimo\". O verbo e os pronomes concordam na 3ª pessoa: \"Vossa Excelência sabe que seu pedido...\".",
 "Fechos: \"Respeitosamente\" para autoridades de hierarquia superior (inclusive o Presidente da República); \"Atenciosamente\" para autoridades de mesma hierarquia ou de hierarquia inferior."
], [
 ("Pelo Manual de Redação da Presidência da República, o fecho \"Respeitosamente\" é empregado para autoridades de hierarquia superior.", True, "Correto. Para mesma hierarquia ou inferior, usa-se \"Atenciosamente\"."),
 ("O vocativo \"Excelentíssimo Senhor\" deve ser empregado para qualquer autoridade tratada por Vossa Excelência.", False, "Errado. \"Excelentíssimo Senhor\" é reservado aos chefes de Poder. As demais autoridades recebem \"Senhor\" seguido do cargo."),
 ("Em comunicações oficiais, a forma correta é \"Vossa Excelência sabe que vossa decisão é importante\".", False, "Errado. Os pronomes de tratamento levam verbos e possessivos na 3ª pessoa: \"Vossa Excelência sabe que sua decisão...\"."),
 ("Na 3ª edição do Manual de Redação, o aviso e o memorando foram unificados no padrão ofício.", True, "Correto. Todas essas comunicações passaram a se chamar ofício."),
 ("A impessoalidade é um dos atributos da redação oficial.", True, "Correto. O texto oficial deve evitar impressões pessoais de quem o escreve."),
]),
]),

("Ética no Serviço Público", [

("Código de Ética do Servidor (Decreto nº 1.171/1994)", [
 "O Código de Ética Profissional do Servidor Público Civil do Poder Executivo Federal foi aprovado pelo Decreto nº 1.171/1994. Ele é dividido em regras deontológicas, principais deveres, vedações e regras sobre as Comissões de Ética.",
 "Regras deontológicas: a dignidade, o decoro, o zelo, a eficácia e a consciência dos princípios morais são primados maiores que devem nortear o servidor. O servidor deve decidir não somente entre o legal e o ilegal, o justo e o injusto, mas principalmente entre o honesto e o desonesto. A moralidade da administração não se limita à distinção entre o bem e o mal.",
 "Deveres, entre outros: desempenhar com rapidez e rendimento as atribuições; ser cortês e atencioso com os usuários; ser assíduo e frequente; abster-se de exercer a função com finalidade estranha ao interesse público; apresentar-se ao trabalho com vestimentas adequadas.",
 "Vedações, entre outras: usar o cargo para obter favorecimento para si ou para outrem; prejudicar deliberadamente a reputação de colegas ou usuários; ser conivente com erro ou infração ao Código; receber presente, gratificação ou vantagem de qualquer espécie para o cumprimento da sua função; retirar documentos da repartição sem autorização; apresentar-se embriagado habitualmente.",
 "Para fins do Código, servidor público é todo aquele que, por força de lei, contrato ou qualquer ato jurídico, preste serviços de natureza permanente, temporária ou excepcional, ainda que sem retribuição financeira, ligado direta ou indiretamente a qualquer órgão do poder estatal."
], [
 ("O conceito de servidor público do Código de Ética abrange quem presta serviço temporário ou excepcional, ainda que sem retribuição financeira.", True, "Correto. É o conceito amplo do inciso XXIV do Código."),
 ("A pena aplicável pela Comissão de Ética ao servidor que viola o Código é a suspensão por até 30 dias.", False, "Errado. A pena aplicável pela Comissão de Ética é a de censura."),
 ("Segundo o Código, o servidor deve decidir não apenas entre o legal e o ilegal, mas principalmente entre o honesto e o desonesto.", True, "Correto. É uma das regras deontológicas do Código."),
 ("É permitido ao servidor receber presentes de usuários como forma de agradecimento pelo cumprimento de suas funções, desde que de pequeno valor.", False, "Errado. O Código veda receber presente, gratificação ou vantagem de qualquer espécie para o cumprimento da função."),
 ("Ser cortês e atencioso com os usuários dos serviços públicos é um dos deveres do servidor.", True, "Correto. Faz parte dos principais deveres do Código."),
]),

("Sistema de Gestão da Ética (Decreto nº 6.029/2007)", [
 "O Decreto nº 6.029/2007 instituiu o Sistema de Gestão da Ética do Poder Executivo Federal, que integra a Comissão de Ética Pública (CEP), as Comissões de Ética dos órgãos e entidades e as demais comissões.",
 "A Comissão de Ética Pública é composta por 7 brasileiros de idoneidade moral, reputação ilibada e notória experiência em administração pública, designados pelo Presidente da República para mandatos de 3 anos, não coincidentes, permitida uma única recondução.",
 "As Comissões de Ética dos órgãos e entidades são compostas por 3 membros titulares e respectivos suplentes, escolhidos entre servidores e empregados do quadro permanente, com mandatos não coincidentes de 3 anos.",
 "O procedimento de apuração de infração ética é mantido com a chancela de \"reservado\" até que esteja concluído. A atuação no âmbito da Comissão de Ética não enseja remuneração e é considerada prestação de relevante serviço público."
], [
 ("A Comissão de Ética Pública é composta por 7 membros designados pelo Presidente da República, com mandato de 3 anos.", True, "Correto. Art. 3º do Decreto nº 6.029/2007."),
 ("Os membros das Comissões de Ética recebem remuneração adicional pelo trabalho na comissão.", False, "Errado. O trabalho não é remunerado e é considerado prestação de relevante serviço público."),
 ("As Comissões de Ética dos órgãos e entidades são compostas por 3 membros titulares e respectivos suplentes.", True, "Correto. Art. 5º do Decreto nº 6.029/2007."),
 ("O procedimento de apuração de infração ética é público desde a sua instauração.", False, "Errado. Ele tem a chancela de \"reservado\" até ser concluído."),
]),
]),

("Noções de Direito Constitucional", [

("Direitos e deveres individuais e coletivos", [
 "O art. 5º da Constituição garante a brasileiros e estrangeiros residentes no País a inviolabilidade do direito à vida, à liberdade, à igualdade, à segurança e à propriedade. Segundo o STF, os direitos também alcançam estrangeiros não residentes que estejam no território.",
 "Princípio da legalidade: ninguém será obrigado a fazer ou deixar de fazer alguma coisa senão em virtude de lei. É livre a manifestação do pensamento, sendo vedado o anonimato.",
 "A casa é asilo inviolável. Sem consentimento do morador, só se entra em caso de flagrante delito, desastre ou para prestar socorro (a qualquer hora), ou durante o dia, por determinação judicial.",
 "São inafiançáveis e imprescritíveis a prática do racismo e a ação de grupos armados contra a ordem constitucional e o Estado Democrático. São inafiançáveis e insuscetíveis de graça ou anistia a tortura, o tráfico de drogas, o terrorismo e os crimes hediondos.",
 "As normas definidoras dos direitos e garantias fundamentais têm aplicação imediata. Os tratados de direitos humanos aprovados em cada Casa do Congresso, em dois turnos, por 3/5 dos votos, equivalem a emendas constitucionais."
], [
 ("Por determinação judicial, a casa pode ser invadida a qualquer hora do dia ou da noite.", False, "Errado. Por ordem judicial, a entrada só pode ocorrer durante o dia (art. 5º, XI)."),
 ("A prática do racismo constitui crime inafiançável e imprescritível.", True, "Correto. Art. 5º, XLII, da Constituição."),
 ("A manifestação do pensamento é livre, sendo vedado o anonimato.", True, "Correto. Art. 5º, IV."),
 ("Os tratados internacionais de direitos humanos aprovados por maioria simples no Congresso Nacional equivalem a emendas constitucionais.", False, "Errado. Exige-se aprovação em cada Casa, em dois turnos, por 3/5 dos votos dos respectivos membros (art. 5º, § 3º)."),
]),

("Remédios constitucionais", [
 "Habeas corpus: protege a liberdade de locomoção contra ilegalidade ou abuso de poder. É gratuito e pode ser impetrado por qualquer pessoa, sem advogado.",
 "Habeas data: assegura o conhecimento e a retificação de informações relativas à pessoa do impetrante constantes de registros ou bancos de dados de entidades governamentais ou de caráter público. É gratuito.",
 "Mandado de segurança: protege direito líquido e certo, não amparado por habeas corpus ou habeas data, contra ilegalidade ou abuso de poder de autoridade pública. O mandado de segurança coletivo pode ser impetrado por partido político com representação no Congresso, organização sindical, entidade de classe ou associação legalmente constituída e em funcionamento há pelo menos 1 ano.",
 "Mandado de injunção: cabe quando a falta de norma regulamentadora torna inviável o exercício de direitos e liberdades constitucionais. Ação popular: qualquer cidadão pode propô-la para anular ato lesivo ao patrimônio público, à moralidade administrativa, ao meio ambiente e ao patrimônio histórico e cultural; o autor fica isento de custas, salvo comprovada má-fé."
], [
 ("O habeas data é o instrumento adequado para o segurado obter informações sobre si constantes de bancos de dados do INSS.", True, "Correto. O INSS é entidade governamental, e o habeas data protege o acesso a informações relativas ao impetrante."),
 ("A ação popular pode ser proposta por qualquer pessoa, inclusive estrangeiros e pessoas jurídicas.", False, "Errado. A ação popular só pode ser proposta por cidadão, isto é, quem está no gozo dos direitos políticos."),
 ("O mandado de segurança coletivo pode ser impetrado por associação legalmente constituída e em funcionamento há pelo menos 1 ano.", True, "Correto. Art. 5º, LXX, b, da Constituição."),
 ("O mandado de injunção protege a liberdade de locomoção.", False, "Errado. Quem protege a liberdade de locomoção é o habeas corpus. O mandado de injunção supre a falta de norma regulamentadora."),
]),

("Direitos sociais, nacionalidade e direitos políticos", [
 "Direitos sociais (art. 6º): educação, saúde, alimentação, trabalho, moradia, transporte, lazer, segurança, previdência social, proteção à maternidade e à infância e assistência aos desamparados.",
 "Nacionalidade: são brasileiros natos os nascidos no Brasil, ainda que de pais estrangeiros, desde que estes não estejam a serviço de seu país. São privativos de brasileiro nato os cargos de Presidente e Vice-Presidente da República, Presidente da Câmara e do Senado, Ministro do STF, carreira diplomática, oficial das Forças Armadas e Ministro de Estado da Defesa.",
 "Direitos políticos: o alistamento eleitoral e o voto são obrigatórios para os maiores de 18 anos e facultativos para os analfabetos, os maiores de 70 anos e os maiores de 16 e menores de 18 anos. Não podem se alistar os estrangeiros e, durante o serviço militar obrigatório, os conscritos.",
 "Idades mínimas para cargos eletivos: 35 anos (Presidente, Vice e Senador), 30 anos (Governador e Vice), 21 anos (Deputados, Prefeito, Vice-Prefeito e juiz de paz) e 18 anos (Vereador)."
], [
 ("A previdência social e a assistência aos desamparados estão entre os direitos sociais previstos no art. 6º da Constituição.", True, "Correto."),
 ("O cargo de Ministro do Superior Tribunal de Justiça é privativo de brasileiro nato.", False, "Errado. Entre os ministros de tribunais, só os do STF precisam ser natos."),
 ("O voto é facultativo para os maiores de 70 anos.", True, "Correto. Art. 14, § 1º, II, b."),
 ("A idade mínima para concorrer ao cargo de Senador é de 30 anos.", False, "Errado. A idade mínima para Senador é de 35 anos."),
]),

("Administração pública (arts. 37 a 41)", [
 "A administração pública direta e indireta obedecerá aos princípios de legalidade, impessoalidade, moralidade, publicidade e eficiência (LIMPE).",
 "Os cargos, empregos e funções públicas são acessíveis aos brasileiros e aos estrangeiros, na forma da lei. A investidura em cargo ou emprego efetivo depende de aprovação prévia em concurso público, ressalvadas as nomeações para cargo em comissão de livre nomeação e exoneração. As funções de confiança são exercidas exclusivamente por servidores ocupantes de cargo efetivo.",
 "O concurso tem validade de até 2 anos, prorrogável uma vez, por igual período. É vedada a acumulação remunerada de cargos públicos, exceto, havendo compatibilidade de horários: dois cargos de professor; um de professor com outro técnico ou científico; dois de profissionais de saúde com profissões regulamentadas.",
 "São estáveis após 3 anos de efetivo exercício os servidores nomeados para cargo de provimento efetivo em virtude de concurso público, sendo obrigatória a avaliação especial de desempenho. O servidor estável só perde o cargo por sentença judicial transitada em julgado, processo administrativo com ampla defesa, avaliação periódica de desempenho ou excesso de despesa com pessoal.",
 "As pessoas jurídicas de direito público e as de direito privado prestadoras de serviços públicos respondem pelos danos que seus agentes causarem a terceiros, assegurado o direito de regresso contra o responsável nos casos de dolo ou culpa (art. 37, § 6º)."
], [
 ("O prazo de validade do concurso público é de até 2 anos, prorrogável uma única vez por igual período.", True, "Correto. Art. 37, III, da Constituição."),
 ("As funções de confiança podem ser exercidas por pessoas sem vínculo com a administração.", False, "Errado. As funções de confiança são exclusivas de servidores ocupantes de cargo efetivo (art. 37, V)."),
 ("É permitida a acumulação remunerada de dois cargos de professor, havendo compatibilidade de horários.", True, "Correto. Art. 37, XVI, a."),
 ("O servidor nomeado em virtude de concurso público torna-se estável após 2 anos de efetivo exercício.", False, "Errado. Desde a EC nº 19/1998, a estabilidade é adquirida após 3 anos de efetivo exercício."),
 ("A responsabilidade civil das pessoas jurídicas de direito público pelos danos causados por seus agentes a terceiros é objetiva.", True, "Correto. O art. 37, § 6º, adota a teoria do risco administrativo, com direito de regresso contra o agente em caso de dolo ou culpa."),
]),
]),

("Noções de Direito Administrativo", [

("Estado, administração pública e princípios", [
 "Estado é a pessoa jurídica de direito público composta por povo, território e governo soberano. Governo é a atividade política de direção. Administração pública, em sentido subjetivo, é o conjunto de órgãos e entidades que exercem a função administrativa; em sentido objetivo, é a própria atividade administrativa.",
 "Princípios expressos (art. 37 da Constituição): legalidade, impessoalidade, moralidade, publicidade e eficiência. Pela legalidade, o administrador só pode fazer o que a lei permite, enquanto o particular pode fazer tudo o que a lei não proíbe.",
 "Princípios implícitos: supremacia do interesse público sobre o privado, indisponibilidade do interesse público, autotutela (a administração pode anular seus atos ilegais e revogar os inconvenientes), razoabilidade, proporcionalidade, motivação, segurança jurídica e continuidade do serviço público.",
 "As fontes do direito administrativo são a lei (fonte primária), a jurisprudência, a doutrina e os costumes."
], [
 ("Pelo princípio da legalidade, a administração pública só pode fazer o que a lei autoriza.", True, "Correto. É a legalidade estrita aplicável à administração."),
 ("O princípio da autotutela permite à administração anular seus próprios atos ilegais e revogar os inconvenientes ou inoportunos.", True, "Correto. Súmula 473 do STF."),
 ("A supremacia do interesse público é um princípio expresso no caput do art. 37 da Constituição.", False, "Errado. É um princípio implícito. Os expressos no caput são legalidade, impessoalidade, moralidade, publicidade e eficiência."),
 ("O princípio da impessoalidade veda que a atuação administrativa seja utilizada para promoção pessoal de autoridades.", True, "Correto. Art. 37, § 1º, da Constituição."),
]),

("Organização administrativa", [
 "Administração direta: conjunto de órgãos integrados à estrutura da União, dos Estados, do DF e dos Municípios (ministérios, secretarias). Órgãos não têm personalidade jurídica.",
 "Administração indireta: entidades com personalidade jurídica própria. Autarquias: pessoas jurídicas de direito público, criadas por lei específica, para atividades típicas de Estado (o INSS é autarquia federal vinculada ao Ministério da Previdência Social). Fundações públicas. Empresas públicas e sociedades de economia mista: pessoas jurídicas de direito privado cuja criação é autorizada por lei.",
 "Descentralização: distribuição da atividade a outra pessoa jurídica (por outorga, com transferência da titularidade por lei, ou por delegação, só da execução por contrato ou ato). Desconcentração: distribuição de competências entre órgãos dentro da mesma pessoa jurídica, com hierarquia.",
 "Entre a administração direta e as entidades da indireta não há hierarquia, mas vinculação e controle finalístico (supervisão ministerial)."
], [
 ("O INSS é uma autarquia federal e, portanto, integra a administração indireta.", True, "Correto. Autarquias são entidades da administração indireta, com personalidade jurídica de direito público."),
 ("A empresa pública é criada diretamente por lei específica, assim como a autarquia.", False, "Errado. A lei específica cria a autarquia, mas apenas autoriza a criação de empresa pública e sociedade de economia mista (art. 37, XIX)."),
 ("A criação de uma superintendência regional dentro da estrutura do INSS é exemplo de desconcentração.", True, "Correto. Há distribuição interna de competências dentro da mesma pessoa jurídica."),
 ("Existe relação de hierarquia entre os ministérios e as autarquias a eles vinculadas.", False, "Errado. Há vinculação e controle finalístico (tutela), não hierarquia."),
]),

("Agentes públicos e Lei nº 8.112/1990: provimento e vacância", [
 "Agentes públicos são todas as pessoas que exercem função pública, ainda que transitoriamente ou sem remuneração. Espécies: agentes políticos, servidores públicos (estatutários), empregados públicos (celetistas), temporários e particulares em colaboração.",
 "A Lei nº 8.112/1990 é o Regime Jurídico Único dos servidores civis da União, das autarquias e das fundações públicas federais. Formas de provimento (art. 8º): nomeação, promoção, readaptação, reversão, aproveitamento, reintegração e recondução.",
 "A posse ocorre em até 30 dias da publicação do ato de provimento, e o servidor tem 15 dias para entrar em exercício após a posse. Só há posse nos casos de provimento por nomeação.",
 "Vacância (art. 33): exoneração, demissão, promoção, readaptação, aposentadoria, posse em outro cargo inacumulável e falecimento. A exoneração não é punição; a demissão é penalidade.",
 "Reintegração: retorno do servidor estável ao cargo após invalidação da demissão. Reversão: retorno do aposentado. Aproveitamento: retorno do servidor em disponibilidade. Recondução: retorno do servidor estável ao cargo anterior por inabilitação em estágio probatório em outro cargo ou reintegração do anterior ocupante."
], [
 ("A posse deve ocorrer no prazo de 30 dias contados da publicação do ato de provimento.", True, "Correto. Art. 13, § 1º, da Lei nº 8.112/1990."),
 ("A demissão e a exoneração são penalidades disciplinares previstas na Lei nº 8.112/1990.", False, "Errado. Só a demissão é penalidade. A exoneração não tem caráter punitivo."),
 ("A reintegração é a reinvestidura do servidor estável no cargo anteriormente ocupado, quando invalidada a sua demissão por decisão administrativa ou judicial.", True, "Correto. Art. 28 da Lei nº 8.112/1990."),
 ("O servidor empossado tem 30 dias para entrar em exercício.", False, "Errado. O prazo para entrar em exercício é de 15 dias contados da posse (art. 15, § 1º)."),
 ("A reversão é o retorno à atividade de servidor aposentado.", True, "Correto. Art. 25 da Lei nº 8.112/1990."),
]),

("Lei nº 8.112/1990: direitos, deveres e regime disciplinar", [
 "Penalidades disciplinares (art. 127): advertência, suspensão (até 90 dias), demissão, cassação de aposentadoria ou disponibilidade, destituição de cargo em comissão e destituição de função comissionada.",
 "Prescrição da ação disciplinar: 5 anos para demissão, cassação e destituição; 2 anos para suspensão; 180 dias para advertência, contados da data em que o fato se tornou conhecido.",
 "Sindicância: prazo de até 30 dias, prorrogável por igual período; pode resultar em arquivamento, advertência, suspensão de até 30 dias ou instauração de processo disciplinar. Processo administrativo disciplinar (PAD): conduzido por comissão de 3 servidores estáveis, com prazo de até 60 dias, prorrogável por igual período.",
 "As responsabilidades civil, penal e administrativa podem se cumular e são independentes entre si. A responsabilidade administrativa é afastada no caso de absolvição criminal que negue a existência do fato ou a sua autoria."
], [
 ("A suspensão disciplinar prevista na Lei nº 8.112/1990 não pode exceder 90 dias.", True, "Correto. Art. 130 da Lei nº 8.112/1990."),
 ("A absolvição criminal por falta de provas afasta automaticamente a responsabilidade administrativa do servidor.", False, "Errado. Só afasta a responsabilidade administrativa a absolvição que negue a existência do fato ou a autoria."),
 ("O processo administrativo disciplinar é conduzido por comissão composta por 3 servidores estáveis.", True, "Correto. Art. 149 da Lei nº 8.112/1990."),
 ("A ação disciplinar prescreve em 2 anos quanto às infrações puníveis com demissão.", False, "Errado. Prescreve em 5 anos para demissão, cassação e destituição. O prazo de 2 anos é para suspensão."),
 ("Da sindicância pode resultar a aplicação de suspensão de até 30 dias.", True, "Correto. Art. 145, II, da Lei nº 8.112/1990."),
]),

("Poderes administrativos", [
 "Poder hierárquico: organiza a estrutura interna, permitindo dar ordens, fiscalizar, delegar e avocar competências e rever atos de subordinados.",
 "Poder disciplinar: permite apurar infrações e aplicar penalidades a servidores e a particulares que mantêm vínculo especial com a administração (como contratados).",
 "Poder regulamentar (normativo): permite ao chefe do Executivo editar decretos e regulamentos para a fiel execução das leis, sem inovar no ordenamento.",
 "Poder de polícia: limita e condiciona o exercício de direitos individuais em benefício do interesse público. Atributos: discricionariedade, autoexecutoriedade e coercibilidade.",
 "Abuso de poder: gênero que abrange o excesso de poder (o agente atua além de sua competência) e o desvio de poder ou de finalidade (o agente atua dentro da competência, mas com finalidade diversa do interesse público)."
], [
 ("A aplicação de multa a estabelecimento comercial por descumprimento de normas sanitárias decorre do poder de polícia.", True, "Correto. O poder de polícia condiciona o exercício de direitos em favor do interesse público."),
 ("O desvio de finalidade ocorre quando o agente atua fora dos limites da sua competência.", False, "Errado. Atuar fora da competência é excesso de poder. Desvio de finalidade é atuar dentro da competência, mas com fim diverso do interesse público."),
 ("O poder disciplinar alcança os particulares que mantêm vínculo especial com a administração, como os contratados.", True, "Correto. Não alcança, porém, os particulares em geral, sem vínculo."),
 ("Pelo poder regulamentar, o Presidente da República pode editar decreto que crie obrigações não previstas em lei.", False, "Errado. O decreto regulamentar serve à fiel execução da lei e não pode inovar no ordenamento."),
]),

("Atos administrativos", [
 "Elementos (requisitos) do ato administrativo: competência, finalidade, forma, motivo e objeto. Competência, finalidade e forma são, em regra, vinculados; motivo e objeto compõem o mérito nos atos discricionários.",
 "Atributos: presunção de legitimidade e veracidade, imperatividade, autoexecutoriedade e tipicidade.",
 "Anulação: extinção do ato por ilegalidade, com efeitos retroativos (ex tunc); pode ser feita pela administração (de ofício) ou pelo Judiciário. Revogação: extinção de ato válido por conveniência e oportunidade, com efeitos para o futuro (ex nunc); só pode ser feita pela administração.",
 "Convalidação: correção de vício sanável (competência não exclusiva, forma não essencial), desde que não haja lesão ao interesse público nem prejuízo a terceiros. Atos vinculados não admitem margem de escolha; atos discricionários admitem, nos limites da lei."
], [
 ("A revogação do ato administrativo produz efeitos retroativos.", False, "Errado. A revogação produz efeitos para o futuro (ex nunc). A anulação é que retroage."),
 ("O Poder Judiciário pode anular atos administrativos ilegais, mas não pode revogar atos da administração por razões de conveniência e oportunidade.", True, "Correto. A revogação é exclusiva da administração que praticou o ato."),
 ("A presunção de legitimidade é um atributo do ato administrativo.", True, "Correto. O ato presume-se conforme a lei até prova em contrário."),
 ("Vício de competência exclusiva pode ser convalidado pela autoridade superior.", False, "Errado. Só são convalidáveis os vícios de competência não exclusiva e de forma não essencial."),
]),

("Serviços públicos", [
 "Serviço público é toda atividade prestada pela administração, ou por seus delegados, para satisfazer necessidades da coletividade, sob regime de direito público.",
 "Princípios (Lei nº 8.987/1995): serviço adequado é o que satisfaz as condições de regularidade, continuidade, eficiência, segurança, atualidade, generalidade, cortesia na sua prestação e modicidade das tarifas.",
 "Concessão: delegação da prestação do serviço, feita pelo poder concedente, mediante licitação (concorrência ou diálogo competitivo), a pessoa jurídica ou consórcio de empresas, por prazo determinado.",
 "Permissão: delegação, a título precário, mediante licitação, a pessoa física ou jurídica, formalizada por contrato de adesão. Autorização: ato administrativo unilateral, discricionário e precário."
], [
 ("A concessão de serviço público pode ser feita a pessoa física.", False, "Errado. A concessão é feita a pessoa jurídica ou consórcio de empresas. A permissão é que admite pessoa física."),
 ("A modicidade das tarifas é um dos requisitos do serviço público adequado.", True, "Correto. Art. 6º, § 1º, da Lei nº 8.987/1995."),
 ("A permissão de serviço público é formalizada por contrato de adesão.", True, "Correto. Art. 40 da Lei nº 8.987/1995."),
 ("A concessão de serviço público dispensa licitação.", False, "Errado. A concessão exige licitação (art. 175 da Constituição)."),
]),

("Controle e responsabilidade civil do Estado", [
 "Controle administrativo: exercido pela própria administração sobre seus atos (autotutela), de ofício ou por provocação. Controle legislativo: exercido pelo Congresso Nacional, com o auxílio do Tribunal de Contas da União, nos aspectos contábil, financeiro, orçamentário, operacional e patrimonial. Controle judicial: exercido pelo Judiciário, apenas quanto à legalidade e à legitimidade, sem invadir o mérito administrativo.",
 "Responsabilidade civil do Estado: é objetiva, pela teoria do risco administrativo (art. 37, § 6º, da Constituição). A vítima precisa provar o dano e o nexo causal com a conduta do agente, mas não a culpa.",
 "Excludentes ou atenuantes: culpa exclusiva da vítima, caso fortuito, força maior e fato de terceiro. A culpa concorrente da vítima reduz a indenização.",
 "O Estado tem direito de regresso contra o agente que causou o dano, desde que comprove dolo ou culpa. Segundo o STF, a vítima deve processar o Estado, e não diretamente o agente (tese da dupla garantia)."
], [
 ("A responsabilidade civil do Estado por danos causados por seus agentes, no exercício da função, é objetiva.", True, "Correto. Basta comprovar o dano e o nexo causal."),
 ("O Poder Judiciário pode rever o mérito dos atos administrativos discricionários, substituindo a escolha do administrador.", False, "Errado. O controle judicial se limita à legalidade e à legitimidade, sem substituir o juízo de conveniência e oportunidade."),
 ("A culpa exclusiva da vítima é causa excludente da responsabilidade civil do Estado.", True, "Correto. Ela rompe o nexo causal."),
 ("O direito de regresso do Estado contra o agente causador do dano independe de dolo ou culpa do agente.", False, "Errado. A responsabilidade do agente perante o Estado é subjetiva: exige dolo ou culpa."),
]),

("Improbidade administrativa (Lei nº 8.429/1992)", [
 "A Lei nº 8.429/1992, alterada pela Lei nº 14.230/2021, trata dos atos de improbidade administrativa. Após a reforma, todos os atos de improbidade exigem dolo: não há mais improbidade culposa.",
 "Espécies: atos que importam enriquecimento ilícito (art. 9º), atos que causam lesão ao erário (art. 10) e atos que atentam contra os princípios da administração pública (art. 11).",
 "Sanções possíveis, conforme a espécie: perda dos bens acrescidos ilicitamente, ressarcimento do dano, perda da função pública, suspensão dos direitos políticos, multa civil e proibição de contratar com o poder público.",
 "As sanções de improbidade têm natureza civil e são aplicadas pelo Poder Judiciário, sem prejuízo das sanções penais e administrativas."
], [
 ("Após a Lei nº 14.230/2021, os atos de improbidade administrativa exigem dolo, não sendo mais punível a modalidade culposa.", True, "Correto. A reforma exigiu dolo para todas as espécies."),
 ("As sanções por improbidade administrativa são aplicadas pela própria administração, em processo administrativo disciplinar.", False, "Errado. As sanções da Lei nº 8.429/1992 são aplicadas pelo Poder Judiciário, em ação de improbidade."),
 ("Receber vantagem econômica para facilitar a concessão irregular de benefício é ato de improbidade que importa enriquecimento ilícito.", True, "Correto. É hipótese do art. 9º da Lei nº 8.429/1992."),
 ("A condenação por improbidade impede a aplicação de sanções penais pelo mesmo fato.", False, "Errado. As instâncias são independentes: as sanções de improbidade não excluem as penais e administrativas."),
]),

("Processo administrativo (Lei nº 9.784/1999)", [
 "A Lei nº 9.784/1999 regula o processo administrativo no âmbito da administração pública federal. Ela se aplica de forma subsidiária aos processos com lei própria.",
 "Prazos gerais: o interessado tem 10 dias para interpor recurso, contados da ciência ou divulgação da decisão. A administração tem até 30 dias para decidir, após concluída a instrução, prorrogáveis por igual período mediante motivação. O recurso é dirigido à autoridade que proferiu a decisão, que, se não a reconsiderar em 5 dias, o encaminha à autoridade superior. O recurso tramita por no máximo 3 instâncias administrativas.",
 "O direito da administração de anular atos de que decorram efeitos favoráveis aos destinatários decai em 5 anos, salvo comprovada má-fé. Atenção: para os benefícios previdenciários, a Lei nº 8.213/1991 fixa prazo especial de 10 anos.",
 "Em regra, o recurso administrativo não tem efeito suspensivo. Não podem ser objeto de delegação a edição de atos normativos, a decisão de recursos administrativos e as matérias de competência exclusiva."
], [
 ("Pela Lei nº 9.784/1999, o prazo para interposição de recurso administrativo é de 10 dias, salvo disposição legal específica.", True, "Correto. Art. 59 da Lei nº 9.784/1999."),
 ("A decisão de recursos administrativos pode ser objeto de delegação.", False, "Errado. A decisão de recursos administrativos é indelegável (art. 13, II)."),
 ("Em regra, o recurso administrativo tramita por no máximo 3 instâncias administrativas.", True, "Correto. Art. 57 da Lei nº 9.784/1999."),
 ("O prazo decadencial de 5 anos da Lei nº 9.784/1999 prevalece sobre o prazo de 10 anos da Lei nº 8.213/1991 para o INSS anular a concessão de benefícios.", False, "Errado. A Lei nº 8.213/1991 é especial e fixa 10 anos para o INSS (art. 103-A). A Lei nº 9.784/1999 se aplica apenas subsidiariamente."),
]),
]),

("Noções de Informática", [

("Internet e intranet", [
 "Internet é a rede mundial de computadores, baseada no conjunto de protocolos TCP/IP. Intranet é uma rede privada de uma organização que usa as mesmas tecnologias da internet (TCP/IP, HTTP, navegadores), com acesso restrito aos seus usuários. Extranet é a parte da intranet aberta, de forma controlada, a usuários externos autorizados, como fornecedores e parceiros.",
 "Protocolos: HTTP e HTTPS (páginas web; o HTTPS usa criptografia TLS), FTP (transferência de arquivos), SMTP (envio de e-mail), POP3 e IMAP (recebimento de e-mail), DNS (tradução de nomes de domínio em endereços IP).",
 "URL é o endereço de um recurso na internet: protocolo://domínio/caminho. Na computação em nuvem, recursos são acessados pela internet sob demanda (SaaS, PaaS, IaaS)."
], [
 ("A intranet utiliza as mesmas tecnologias da internet, como o protocolo TCP/IP e os navegadores, mas tem acesso restrito aos usuários da organização.", True, "Correto. A diferença está no acesso, não na tecnologia."),
 ("A extranet é uma rede totalmente isolada que não permite acesso de usuários externos.", False, "Errado. A extranet permite o acesso controlado de usuários externos autorizados, como parceiros e fornecedores."),
 ("O DNS é responsável por traduzir nomes de domínio em endereços IP.", True, "Correto."),
 ("O protocolo SMTP é utilizado para o recebimento de mensagens de e-mail pelo cliente de correio.", False, "Errado. O SMTP envia mensagens. Para receber, usam-se POP3 ou IMAP."),
]),

("LibreOffice Writer e Impress", [
 "O LibreOffice é uma suíte de escritório livre e gratuita. O Writer edita textos (formato padrão .odt), o Calc trabalha com planilhas (.ods) e o Impress, com apresentações (.odp). Todos podem abrir e salvar arquivos do Microsoft Office e exportar diretamente para PDF.",
 "No Writer: estilos de parágrafo padronizam a formatação e permitem gerar sumário automático; o recurso Localizar e substituir procura e troca textos; o controle de alterações registra as edições feitas por diferentes revisores.",
 "No Impress: a apresentação é exibida em tela cheia a partir do primeiro slide com a tecla F5; o slide mestre define o layout e a formatação comuns a todos os slides; transições são efeitos entre slides e animações são efeitos em objetos dentro do slide."
], [
 ("O formato de arquivo padrão do LibreOffice Writer é o .odt.", True, "Correto. ODT é o formato aberto de texto (OpenDocument Text)."),
 ("O LibreOffice Writer não consegue abrir nem salvar arquivos no formato .docx do Microsoft Word.", False, "Errado. O Writer abre e salva arquivos .docx."),
 ("No Impress, o slide mestre permite definir a formatação comum a todos os slides da apresentação.", True, "Correto."),
 ("Para exportar um documento para PDF, o LibreOffice exige a instalação de um programa adicional.", False, "Errado. A exportação para PDF é nativa no LibreOffice."),
]),

("LibreOffice Calc", [
 "Toda fórmula começa com o sinal de igual (=). Intervalos usam dois-pontos (A1:A10), e argumentos de funções são separados por ponto e vírgula na versão em português.",
 "Funções comuns: SOMA, MÉDIA, MÁXIMO, MÍNIMO, CONT.NÚM (conta células com números), CONT.VALORES (conta células não vazias), CONT.SE (conta células que atendem a um critério), SE (teste condicional) e PROCV (busca em tabela).",
 "Referências: relativa (A1) se ajusta ao copiar a fórmula; absoluta ($A$1) permanece fixa; mista ($A1 ou A$1) fixa só a coluna ou só a linha.",
 "O operador & concatena textos. Referência a outra planilha do mesmo arquivo: =Planilha2.A1 no Calc (o Excel usa ponto de exclamação: Planilha2!A1)."
], [
 ("No Calc, a fórmula =SOMA(A1:A3) soma os valores das células A1, A2 e A3.", True, "Correto. Os dois-pontos indicam o intervalo de A1 a A3."),
 ("Ao copiar a fórmula =$B$2*C2 de D2 para D3, o resultado em D3 será =$B$3*C3.", False, "Errado. $B$2 é referência absoluta e não muda. O resultado será =$B$2*C3."),
 ("A função CONT.SE conta as células de um intervalo que atendem a um critério informado.", True, "Correto."),
 ("No Calc, o operador & é utilizado para multiplicar valores.", False, "Errado. O & concatena (junta) textos. A multiplicação usa o asterisco (*)."),
 ("Se A1 contém 8, a fórmula =SE(A1>=7;\"Aprovado\";\"Reprovado\") retorna \"Aprovado\".", True, "Correto. Como 8 é maior ou igual a 7, a condição é verdadeira."),
]),

("Windows 10", [
 "Atalhos do Windows 10: Windows+E abre o Explorador de Arquivos; Windows+D mostra a área de trabalho; Windows+L bloqueia o computador; Windows+I abre as Configurações; Alt+Tab alterna entre janelas; Ctrl+Shift+Esc abre o Gerenciador de Tarefas; Windows+V abre o histórico da área de transferência (se ativado).",
 "Delete envia o arquivo para a Lixeira; Shift+Delete exclui permanentemente, sem passar pela Lixeira. Arquivos excluídos de pendrives e unidades de rede não vão para a Lixeira.",
 "O Windows Defender (Segurança do Windows) é o antivírus nativo do sistema. O OneDrive sincroniza arquivos com a nuvem da Microsoft.",
 "No Explorador de Arquivos, arrastar um arquivo para outra pasta da mesma unidade move o arquivo; para outra unidade, copia."
], [
 ("No Windows 10, o atalho Windows+L bloqueia o computador.", True, "Correto."),
 ("Arquivos excluídos de um pendrive são enviados para a Lixeira do Windows e podem ser restaurados por ela.", False, "Errado. Arquivos excluídos de unidades removíveis não passam pela Lixeira."),
 ("O atalho Ctrl+Shift+Esc abre diretamente o Gerenciador de Tarefas.", True, "Correto."),
 ("Arrastar um arquivo com o mouse para uma pasta de outra unidade de disco move o arquivo, apagando-o da origem.", False, "Errado. Entre unidades diferentes, o padrão é copiar. Na mesma unidade, o padrão é mover."),
]),

("Navegadores e correio eletrônico", [
 "Navegadores (Chrome, Firefox, Edge) exibem páginas web. Atalhos comuns: Ctrl+T nova aba; Ctrl+W fecha a aba; Ctrl+Shift+T reabre a aba fechada; Ctrl+H histórico; Ctrl+J downloads; Ctrl+D adiciona aos favoritos; Ctrl+Shift+N janela anônima (Chrome).",
 "A navegação anônima (privada) não salva histórico, cookies e dados de formulários no computador após a janela ser fechada, mas não esconde a navegação do provedor, da empresa ou dos sites visitados.",
 "Cookies são pequenos arquivos que os sites gravam no computador para guardar preferências e sessões.",
 "E-mail: Para (destinatário principal), Cc (cópia visível) e Cco (cópia oculta: os demais destinatários não veem esse endereço). Responder envia só ao remetente; Responder a todos inclui os demais destinatários; Encaminhar envia a mensagem, com anexos, a outra pessoa."
], [
 ("A navegação anônima impede que o provedor de internet saiba quais sites foram acessados.", False, "Errado. Ela apenas não guarda histórico e cookies no computador."),
 ("No envio de e-mail, os destinatários inseridos no campo Cco não são visíveis para os demais destinatários.", True, "Correto. Cco significa \"com cópia oculta\"."),
 ("Ao encaminhar uma mensagem, os anexos originais podem ser enviados ao novo destinatário.", True, "Correto. Encaminhar envia a mensagem com seus anexos."),
 ("Cookies são programas maliciosos instalados pelos sites para danificar o computador.", False, "Errado. Cookies são pequenos arquivos de texto usados para guardar preferências e sessões; não são vírus."),
]),

("Segurança da informação", [
 "Pilares: confidencialidade (só quem tem autorização acessa), integridade (a informação não é alterada indevidamente) e disponibilidade (a informação está acessível quando necessário). Também se fala em autenticidade e não repúdio.",
 "Ameaças: vírus (precisa de um hospedeiro e de execução para se propagar); worm (se propaga sozinho pela rede, explorando vulnerabilidades); cavalo de Troia (parece legítimo, mas executa ações maliciosas); ransomware (criptografa os dados e exige resgate); spyware e keylogger (espionam e capturam dados); bot (permite controle remoto, formando botnets); phishing (golpe que imita instituições para roubar dados).",
 "Proteções: antivírus, firewall (filtra o tráfego de rede), atualizações do sistema, senhas fortes, autenticação em dois fatores e backup.",
 "Tipos de backup: completo (copia tudo); incremental (copia o que mudou desde o último backup de qualquer tipo); diferencial (copia o que mudou desde o último backup completo)."
], [
 ("O worm se diferencia do vírus por se propagar automaticamente pela rede, sem precisar se anexar a um arquivo hospedeiro.", True, "Correto."),
 ("O firewall é capaz de remover vírus já instalados no computador.", False, "Errado. O firewall filtra o tráfego de rede. Quem detecta e remove vírus é o antivírus."),
 ("O ransomware sequestra os dados da vítima, geralmente criptografando-os, e exige pagamento para liberá-los.", True, "Correto. O backup atualizado é a principal defesa."),
 ("A integridade é o princípio de segurança que garante que a informação esteja disponível sempre que necessário.", False, "Errado. Isso é disponibilidade. A integridade garante que a informação não seja alterada indevidamente."),
 ("O backup diferencial copia os arquivos alterados desde o último backup completo.", True, "Correto. O incremental é que considera o último backup de qualquer tipo."),
]),
]),

("Raciocínio Lógico-Matemático", [

("Proposições e conectivos", [
 "Proposição é uma sentença declarativa que pode ser classificada como verdadeira ou falsa, mas não as duas coisas. Não são proposições: perguntas, ordens, exclamações e sentenças abertas (com variável, como \"x + 2 = 5\").",
 "Proposição simples tem uma única ideia; composta une proposições por conectivos: negação (não, ~), conjunção (e, ∧), disjunção inclusiva (ou, ∨), disjunção exclusiva (ou... ou, ⊻), condicional (se... então, →) e bicondicional (se e somente se, ↔).",
 "Valores: a conjunção só é verdadeira se as duas forem verdadeiras; a disjunção só é falsa se as duas forem falsas; a condicional só é falsa quando o antecedente é verdadeiro e o consequente é falso; a bicondicional é verdadeira quando as duas têm o mesmo valor; a disjunção exclusiva é verdadeira quando têm valores diferentes."
], [
 ("A frase \"Qual é o horário de atendimento da agência?\" é uma proposição.", False, "Errado. Perguntas não podem ser classificadas como verdadeiras ou falsas."),
 ("A sentença \"x + 3 = 10\" não é uma proposição, pois o valor de x não está determinado.", True, "Correto. É uma sentença aberta."),
 ("A proposição \"Se o segurado contribuiu, então terá direito ao benefício\" é falsa quando o segurado contribuiu e não teve direito ao benefício.", True, "Correto. A condicional só é falsa com antecedente verdadeiro e consequente falso."),
 ("A proposição \"O servidor é técnico ou é analista\" é falsa quando apenas uma das partes é verdadeira.", False, "Errado. A disjunção inclusiva é verdadeira quando pelo menos uma parte é verdadeira."),
 ("Se P é falsa, a proposição P → Q é verdadeira, qualquer que seja o valor de Q.", True, "Correto. Com antecedente falso, a condicional é sempre verdadeira."),
]),

("Tabela-verdade e tautologia", [
 "O número de linhas de uma tabela-verdade é 2 elevado ao número de proposições simples distintas: 2 proposições geram 4 linhas; 3 geram 8; 4 geram 16.",
 "Tautologia: proposição composta sempre verdadeira, quaisquer que sejam os valores das proposições simples. Exemplo: P ∨ ~P.",
 "Contradição: proposição composta sempre falsa. Exemplo: P ∧ ~P.",
 "Contingência: proposição que pode ser verdadeira ou falsa, dependendo dos valores das proposições simples."
], [
 ("A tabela-verdade de uma proposição composta por 3 proposições simples distintas tem 8 linhas.", True, "Correto. 2³ = 8."),
 ("A proposição P ∨ ~P é uma tautologia.", True, "Correto. Uma das duas partes é sempre verdadeira."),
 ("A proposição P ∧ ~P é uma contingência.", False, "Errado. P ∧ ~P é sempre falsa: é uma contradição."),
 ("A tabela-verdade de uma proposição composta por 4 proposições simples distintas tem 8 linhas.", False, "Errado. 2⁴ = 16 linhas."),
]),

("Equivalências e negações", [
 "Equivalências da condicional: P → Q equivale a ~Q → ~P (contrapositiva) e a ~P ∨ Q. A recíproca (Q → P) não é equivalente.",
 "Leis de De Morgan: ~(P ∧ Q) equivale a ~P ∨ ~Q; ~(P ∨ Q) equivale a ~P ∧ ~Q.",
 "Negação da condicional: ~(P → Q) equivale a P ∧ ~Q.",
 "Negação de quantificadores: a negação de \"Todo A é B\" é \"Algum A não é B\"; a negação de \"Nenhum A é B\" é \"Algum A é B\"; a negação de \"Algum A é B\" é \"Nenhum A é B\"."
], [
 ("A proposição \"Se o segurado tem 65 anos, então pode requerer o BPC\" é equivalente a \"Se o segurado não pode requerer o BPC, então não tem 65 anos\".", True, "Correto. É a contrapositiva: P → Q ≡ ~Q → ~P."),
 ("A negação de \"O sistema está lento e a fila está grande\" é \"O sistema não está lento e a fila não está grande\".", False, "Errado. Por De Morgan, a negação é \"O sistema não está lento ou a fila não está grande\"."),
 ("A negação de \"Todos os requerimentos foram analisados\" é \"Algum requerimento não foi analisado\".", True, "Correto."),
 ("A negação de \"Se chove, então a rua alaga\" é \"Se não chove, então a rua não alaga\".", False, "Errado. A negação da condicional é \"Chove e a rua não alaga\"."),
 ("A proposição P → Q é equivalente a ~P ∨ Q.", True, "Correto."),
]),

("Operações com conjuntos", [
 "União (A ∪ B): elementos que pertencem a A ou a B. Interseção (A ∩ B): elementos que pertencem a A e a B ao mesmo tempo. Diferença (A − B): elementos de A que não estão em B. Complementar: elementos do universo que não pertencem ao conjunto.",
 "Número de elementos da união: n(A ∪ B) = n(A) + n(B) − n(A ∩ B). Para três conjuntos: n(A ∪ B ∪ C) = n(A) + n(B) + n(C) − n(A ∩ B) − n(A ∩ C) − n(B ∩ C) + n(A ∩ B ∩ C).",
 "Em problemas com diagramas de Venn, comece pela interseção e vá preenchendo de dentro para fora."
], [
 ("Se uma agência atendeu 120 pessoas, das quais 70 pediram aposentadoria, 60 pediram pensão e 20 pediram ambos, então 10 pessoas não pediram nenhum dos dois.", True, "Correto. Pediram pelo menos um: 70 + 60 − 20 = 110. Nenhum: 120 − 110 = 10."),
 ("Se A = {1, 2, 3, 4} e B = {3, 4, 5}, então A − B = {5}.", False, "Errado. A − B são os elementos de A que não estão em B: {1, 2}."),
 ("A interseção de dois conjuntos é formada pelos elementos que pertencem a ambos ao mesmo tempo.", True, "Correto."),
 ("Se n(A) = 30, n(B) = 20 e n(A ∩ B) = 5, então n(A ∪ B) = 50.", False, "Errado. n(A ∪ B) = 30 + 20 − 5 = 45."),
]),

("Porcentagem", [
 "x% significa x/100. Para calcular 15% de 200: 0,15 × 200 = 30.",
 "Aumento de x%: multiplique por (1 + x/100). Desconto de x%: multiplique por (1 − x/100).",
 "Aumentos e descontos sucessivos se multiplicam: um aumento de 10% seguido de um desconto de 10% resulta em 1,10 × 0,90 = 0,99, isto é, uma redução de 1%.",
 "Variação percentual = (valor final − valor inicial) ÷ valor inicial × 100."
], [
 ("Um benefício de R$ 2.000,00 reajustado em 5% passa a valer R$ 2.100,00.", True, "Correto. 2.000 × 1,05 = 2.100."),
 ("Um aumento de 20% seguido de um desconto de 20% faz o valor voltar ao original.", False, "Errado. 1,20 × 0,80 = 0,96: o valor final é 4% menor que o original."),
 ("Se o número de requerimentos passou de 400 para 500, houve aumento de 25%.", True, "Correto. (500 − 400) ÷ 400 = 0,25."),
 ("Dois descontos sucessivos de 10% equivalem a um desconto único de 20%.", False, "Errado. 0,90 × 0,90 = 0,81: o desconto total é de 19%."),
 ("30% de 30% de um valor correspondem a 9% desse valor.", True, "Correto. 0,30 × 0,30 = 0,09."),
]),
]),
]
