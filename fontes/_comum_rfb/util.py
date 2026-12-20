# Utilitários dos pacotes da Receita Federal (rfb-analista e rfb-auditor).
# As questões são escritas como Q(enunciado, correta, [4 erradas], explicação).
# A posição da alternativa correta (A a E) sai de um hash do enunciado: é fixa entre
# publicações (não muda a cada geração) e fica espalhada entre as cinco letras.
import hashlib


def Q(enunciado, correta, erradas, explicacao):
    if len(erradas) != 4:
        raise ValueError("A FGV usa 5 alternativas: passe 4 erradas. " + enunciado[:60])
    pos = int(hashlib.md5(enunciado.encode("utf-8")).hexdigest(), 16) % 5
    alts = list(erradas)
    alts.insert(pos, correta)
    return (enunciado, alts, pos, explicacao)


def materia(nome, *listas):
    """Junta listas de assuntos (de um ou mais módulos) numa matéria."""
    assuntos = []
    for l in listas:
        assuntos.extend(l)
    return (nome, assuntos)
