# Conhecimentos Específicos (Módulo II, tarde) do Auditor-Fiscal.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_comum_rfb"))
import contab, auditoria, trib, prev, legtrib, comint, adu
from util import materia

MATERIAS = [
    materia("Contabilidade Geral e Avançada", contab.ASSUNTOS, contab.AVANCADA),
    materia("Auditoria", auditoria.ASSUNTOS),
    materia("Direito Tributário", trib.ASSUNTOS),
    materia("Direito Previdenciário", prev.ASSUNTOS),
    materia("Legislação Tributária", legtrib.ASSUNTOS),
    materia("Comércio Internacional", comint.ASSUNTOS),
    materia("Legislação Aduaneira", adu.ASSUNTOS),
]
