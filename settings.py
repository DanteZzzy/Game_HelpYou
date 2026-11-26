# -*- coding: utf-8 -*-
"""
settings.py
-----------
Ponto central de importação do HelpYou.
Re-exporta constantes de 'constants.py', textos de 'texts.py',
configurações de fases de 'stage_configs.py' e helpers de spritesheet.

Mantém compatibilidade total com importações anteriores (from settings import *).
"""
# Constantes de jogo
from constants import *   # noqa: F401,F403

# Textos e nomes
from texts import (        # noqa: F401
    NOMES_ITEM, NOMES_VITIMA, DESC_VITIMA, HUD_NOMES,
    TEXTOS_DISTRATORES, DICAS_ERRO, MSG_ETAPA, MSG_SUCESSO,
    DICAS_GAME_OVER, DICAS_FASE,
)

# Fases
from stage_configs import STAGE_CONFIGS   # noqa: F401

# ----------------------------------------------------------------------------
# SPRITESHEET "itens.png"  (mantido aqui para compatibilidade com sprites.py)
# ----------------------------------------------------------------------------
ARQUIVO_ITENS   = "itens.png"
SHEET_COLUNAS   = 8
SHEET_LINHAS    = 7
SHEET_MARGEM    = (0, 0)

# Mapeamento item -> (linha, coluna)
CELULAS_ITENS = {
    "pano_limpo":  (2, 1),
    "gelo":        (4, 1),
    "tala":        (5, 1),
    "agua":        (7, 2),
    "manteiga":    (3, 4),
    "pasta_dente": (3, 1),
    "atadura":     (2, 2),
    "manta":       (4, 6),
}


def calcular_rects_itens(largura, altura):
    """Devolve {item: pygame.Rect} com os recortes da spritesheet."""
    import pygame
    mx, my = SHEET_MARGEM
    cw = (largura - 2 * mx) // SHEET_COLUNAS
    ch = (altura  - 2 * my) // SHEET_LINHAS
    rects = {}
    for nome, (lin, col) in CELULAS_ITENS.items():
        rects[nome] = pygame.Rect(mx + (col - 1) * cw, my + (lin - 1) * ch, cw, ch)
    return rects
