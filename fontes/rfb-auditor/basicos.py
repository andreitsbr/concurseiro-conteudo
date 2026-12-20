# Conhecimentos Básicos (Módulo I, manhã) do Auditor-Fiscal. Conteúdo compartilhado em fontes/_comum_rfb.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_comum_rfb"))
import lp, ingles, rlm, const, adm, agp, financas, econ, dados
from util import materia

MATERIAS = [
    materia("Língua Portuguesa", lp.ASSUNTOS),
    materia("Língua Inglesa", ingles.ASSUNTOS),
    materia("Raciocínio Lógico-Matemático e Estatística", rlm.ASSUNTOS),
    materia("Direito Constitucional", const.ASSUNTOS),
    materia("Direito Administrativo", adm.ASSUNTOS),
    materia("Economia e Finanças Públicas", econ.ASSUNTOS, financas.ASSUNTOS),
    materia("Administração Geral e Pública", agp.ASSUNTOS),
    materia("Fluência em Dados", dados.ASSUNTOS),
]
