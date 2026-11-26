# -*- coding: utf-8 -*-
"""
constants.py
------------
Constantes globais do HelpYou: janela, cores, regras de jogo e taxas de queda.
Importado por todos os outros módulos.
"""
import pygame

# ----------------------------------------------------------------------------
# JANELA / ÁREA DE JOGO
# ----------------------------------------------------------------------------
LARGURA, ALTURA = 960, 600
FPS = 60
TITULO = "HelpYou"

ALTURA_HUD = 56          # faixa do HUD no topo
PAREDE = 16              # espessura das paredes
# Retângulo do piso (onde o jogador pode andar)
AREA_JOGO = pygame.Rect(PAREDE, ALTURA_HUD + PAREDE,
                        LARGURA - 2 * PAREDE, ALTURA - ALTURA_HUD - 2 * PAREDE)

# ----------------------------------------------------------------------------
# ESTADOS DO JOGO (máquina de estados)
# ----------------------------------------------------------------------------
ESTADO_MENU       = "menu"
ESTADO_INSTRUCOES = "instrucoes"
ESTADO_JOGANDO    = "jogando"
ESTADO_PAUSADO    = "pausado"
ESTADO_TRANSICAO  = "transicao"
ESTADO_VITORIA    = "vitoria"
ESTADO_GAME_OVER  = "game_over"

# ----------------------------------------------------------------------------
# CORES
# ----------------------------------------------------------------------------
BRANCO         = (255, 255, 255)
PRETO          = (0, 0, 0)
CINZA          = (150, 152, 165)
CINZA_ESCURO   = (38, 40, 52)
AMARELO_BRILHO = (255, 230, 60)
VERMELHO       = (225, 55, 55)
VERDE          = (70, 205, 105)
AZUL           = (60, 115, 225)
LARANJA        = (240, 140, 40)
COR_HUD        = (28, 30, 42)
COR_TEXTO      = (240, 240, 245)

# ----------------------------------------------------------------------------
# REGRAS DE JOGO
# ----------------------------------------------------------------------------
VEL_PLAYER      = 190.0   # pixels por segundo
TEMPO_PIA       = 2.0     # segundos segurando E na pia
TEMPO_VITIMA    = 2.5     # segundos segurando E na vítima
PENALIDADE_TEMPO = 10     # segundos perdidos ao usar um distrator
PONTOS_VITIMA   = 100     # pontos base por vítima estabilizada
MULT_COMBO      = 1.5     # multiplicador do combo
COMBO_MINIMO    = 2       # acertos seguidos para ativar o multiplicador
BONUS_POR_SEGUNDO = 5     # bônus por segundo sobrando ao sair pela porta
ALCANCE         = 20      # folga (px) ao redor dos objetos para interagir
TAM_ITEM        = 32      # tamanho (px) dos sprites de item

# Queda de estabilidade (% por segundo) de cada tipo de vítima
DECAY = {
    "queimadura": 2.0,
    "sangramento": 2.5,
    "fratura":    1.5,
    "tontura":    1.0,
    "engasgo":    2.8,
    "desmaio":    1.3,
}

# Token usado quando a etapa exige as MÃOS LIVRES (ex.: manobra de Heimlich)
MAO_VAZIA = "mao_vazia"

# Sequência de itens que cada vítima exige
ETAPAS = {
    "queimadura": ["pano_umido"],
    "sangramento": ["pano_limpo"],
    "fratura":    ["tala"],
    "tontura":    ["agua"],
    "engasgo":    [MAO_VAZIA],
    "desmaio":    ["manta"],
}

# Tratamento de vítima GRAVE (2 etapas)
ETAPAS_GRAVE = {
    "queimadura": ["pano_umido", "pano_limpo"],
    "sangramento": ["pano_limpo", "atadura"],
    "fratura":    ["tala", "atadura"],
}

# Tempo (s) segurando E em cada vítima (padrão = TEMPO_VITIMA)
TEMPO_ACAO = {"engasgo": 3.0}

# Agravamento
AGRAVO_MULT = 1.3
AGRAVO_MAX  = 2.0

# Itens "mito" (distratores): erro grave
DISTRATORES = ("manteiga", "pasta_dente", "gelo")

# Paletas de piso por tipo de cômodo: (cor1, cor2)
PISO_COZINHA   = ((226, 218, 200), (210, 202, 184))
PISO_SALA      = ((196, 170, 140), (184, 158, 128))
PISO_QUARTO    = ((186, 176, 206), (174, 164, 196))
PISO_BANHEIRO  = ((190, 220, 226), (176, 208, 216))
PISO_ESCRITORIO= ((170, 180, 196), (158, 168, 186))
PISO_ARQUIVO   = ((200, 196, 178), (188, 184, 166))
PISO_RECEPCAO  = ((206, 190, 170), (194, 178, 158))
