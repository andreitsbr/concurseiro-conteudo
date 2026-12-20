# Dicas para decorar. Os textos ficam em fontes/_comum_rfb/dicas.py; aqui cada assunto é ligado à sua matéria.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_comum_rfb"))
from dicas_textos import DICAS as _D
import basicos, especificos

DICAS = {(m, a[0]): _D[a[0]] for m, assuntos in basicos.MATERIAS + especificos.MATERIAS for a in assuntos if a[0] in _D}
