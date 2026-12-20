# Conhecimentos Básicos (Módulo I, manhã) do Analista-Tributário. O conteúdo fica em fontes/_comum_rfb,
# compartilhado com o pacote do Auditor-Fiscal; aqui só se dá o nome de cada matéria como no edital.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_comum_rfb"))
import lp, ingles, rlm, const, adm, agp, financas, dados
from util import materia

MATERIAS = [
    materia("Língua Portuguesa", lp.ASSUNTOS),
    materia("Língua Inglesa", ingles.ASSUNTOS),
    materia("Raciocínio Lógico-Matemático e Estatística", rlm.ASSUNTOS),
    materia("Direito Constitucional", const.ASSUNTOS),
    materia("Direito Administrativo", adm.ASSUNTOS),
    materia("Administração Geral e Pública e Finanças Públicas", agp.ASSUNTOS, financas.ASSUNTOS),
    materia("Fluência em Dados", dados.ASSUNTOS),
]
