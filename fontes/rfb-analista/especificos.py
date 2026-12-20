# Conhecimentos Específicos (Módulo II, tarde) do Analista-Tributário.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_comum_rfb"))
import contab, trib, prev, legtrib, adu
from util import materia

MATERIAS = [
    materia("Contabilidade Geral", contab.ASSUNTOS),
    materia("Direito Tributário e Previdenciário", trib.ASSUNTOS, prev.ASSUNTOS),
    materia("Legislação Tributária", legtrib.ASSUNTOS),
    materia("Legislação Aduaneira", adu.ASSUNTOS),
]
