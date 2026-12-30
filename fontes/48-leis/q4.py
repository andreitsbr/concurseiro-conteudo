# Questão de múltipla escolha com 4 alternativas: Q(enunciado, correta, [3 erradas], explicação).
# A posição da correta sai de um hash do enunciado: fixa entre publicações e espalhada entre A e D.
import hashlib


def Q(enunciado, correta, erradas, explicacao):
    if len(erradas) != 3:
        raise ValueError("Passe 3 alternativas erradas: " + enunciado[:60])
    pos = int(hashlib.md5(enunciado.encode("utf-8")).hexdigest(), 16) % 4
    alts = list(erradas)
    alts.insert(pos, correta)
    return (enunciado, alts, pos, explicacao)
