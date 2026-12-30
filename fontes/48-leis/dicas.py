# Uma dica por lei: o par "quem errou / quem acertou" ou a palavra-chave para lembrar.
import parte1, parte2

_D = {
1: "Fouquet ofuscou o rei e caiu; Galileu deu o brilho aos Médici e subiu.",
2: "Amigo inveja; inimigo convertido tem algo a provar. Miguel III x Zhao Kuangyin.",
3: "Pista falsa + cortina de fumaça: mostre um alvo, mire em outro.",
4: "Coriolano falou e foi banido; Luís XIV dizia só 'verei'.",
5: "Zhuge Liang venceu só com a fama: portões abertos, inimigo recua.",
6: "Barnum: falem mal, mas falem de mim. Ser ignorado é pior.",
7: "Tesla fez, Edison levou: os 50 mil dólares que viraram piada.",
8: "Talleyrand abriu a porta de Elba; Napoleão saiu e acabou em Waterloo.",
9: "Mastro discutido = açoite; nariz do Davi 'retocado' com pó = aplauso.",
10: "Lola Montez: a infelicidade contagia (Luís I da Baviera perdeu o trono).",
11: "Necessário > amado. Quem é dispensável é dispensado.",
12: "Lustig devolveu 50 mil a Capone e ganhou 5 mil pela 'honestidade'.",
13: "Corcira x Corinto: Atenas ajudou por interesse, não por gratidão.",
14: "Amigo na conversa, espião na intenção: confidência puxa confidência.",
15: "Xiang Yu poupou Liu Bang, que fundou a dinastia Han. Brasa acesa volta a queimar.",
16: "Deioces: sumiu, fez falta, virou rei. Ausência só depois de presença.",
17: "Fischer x Spassky, Reykjavik 1972: o imprevisível venceu.",
18: "Qin Shi Huang trancado perdeu o império; Luís XIV em Versalhes vigiava todos.",
19: "Cinco perigosos: arrogante, inseguro, desconfiado, serpente de memória longa e o simples.",
20: "Elizabeth I nunca casou: pretendentes em disputa, rainha livre.",
21: "Pareça mais bobo que o esperto: ele baixa a guarda.",
22: "Brecht em 1947: cortês, vago, liberado. Render-se para virar o jogo.",
23: "Rothschild: bancos em toda a Europa, poder numa só família.",
24: "Cortesão: sem ostentação, sem más notícias, nem perto nem longe demais.",
25: "Aurore Dupin virou George Sand: escolha o seu personagem.",
26: "Bórgia usou Remirro e o exibiu em Cesena: a pata do gato se queima.",
27: "Seita em 5 passos: vago, visual, ritual, dinheiro escondido, nós contra eles.",
28: "Ousadia corrige o erro ousado; timidez convida o ataque.",
29: "O fim é tudo: planeje até o resultado e quem fica com ele.",
30: "Houdini e a sprezzatura: o difícil parece fácil, o truque fica guardado.",
31: "Chifres do dilema: qualquer escolha é sua. Ivan, o Terrível, 1564.",
32: "Ouro para Veneza: a fantasia atrai mais que a verdade.",
33: "Brecha na armadura: insegurança, emoção, prazer secreto, reconhecimento.",
34: "Colombo pediu título de almirante e parte dos lucros: aja como rei.",
35: "Fouché atravessou todos os regimes: paciência, depois rapidez.",
36: "Pancho Villa ficou famoso com a perseguição: ignorar é a melhor vingança.",
37: "Rei Sol dançando de Apolo: imagem vale mais que discurso.",
38: "Pense como quiser, vista-se como todos.",
39: "Calmo provoca, irritado erra. Adie a resposta à provocação.",
40: "Grátis sai caro: pague o preço cheio e fique livre.",
41: "Alexandre não repetiu Filipe II: faça o seu próprio caminho.",
42: "Isole o pastor e as ovelhas se dispersam.",
43: "Maria Antonieta perdeu o povo e a cabeça (1793): conquiste corações.",
44: "Quatro espelhos: neutralizador, Narciso, moral e alucinatório.",
45: "Thomas Cromwell mudou rápido demais e foi executado em 1540: devagar com a reforma.",
46: "Cosimo de Médici, rico e discreto: um defeito pequeno afasta a inveja.",
47: "Ciro foi além e Tômiris o derrotou: na vitória, pare.",
48: "Seja água: Esparta rígida caiu, Atenas flexível se reergueu.",
}
DICAS = {}
for mod in (parte1, parte2):
    for m, ass in mod.MATERIAS:
        for a, _, _ in ass:
            n = int(a.split("·")[0].replace("Lei", "").strip())
            DICAS[(m, a)] = _D[n]
