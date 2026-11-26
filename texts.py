# -*- coding: utf-8 -*-
"""
texts.py
--------
Todos os textos e nomes do HelpYou: itens, vítimas, HUD, educativos, dicas.
"""

NOMES_ITEM = {
    "pano_limpo":  "Pano Limpo",
    "pano_umido":  "Pano Úmido",
    "gelo":        "Gelo",
    "tala":        "Tala Rígida",
    "agua":        "Garrafa de Água",
    "manteiga":    "Manteiga",
    "pasta_dente": "Pasta de Dente",
    "atadura":     "Atadura",
    "manta":       "Manta Térmica",
}

NOMES_VITIMA = {
    "queimadura": "Queimadura",
    "sangramento": "Sangramento",
    "fratura":    "Fratura",
    "tontura":    "Tontura",
    "engasgo":    "Engasgo",
    "desmaio":    "Desmaio",
}

# Descrição curta do problema exibida sobre a vítima (balão de texto)
DESC_VITIMA = {
    "queimadura": "Pele queimada",
    "sangramento": "Ferimento aberto",
    "fratura":    "Osso fraturado",
    "tontura":    "Tontura / fraqueza",
    "engasgo":    "Engasgado!",
    "desmaio":    "Desmaiado",
}

# Nomes curtos para as barras do HUD
HUD_NOMES = {
    "queimadura": "Queimad.",
    "sangramento": "Sangram.",
    "fratura":    "Fratura",
    "tontura":    "Tontura",
    "engasgo":    "Engasgo",
    "desmaio":    "Desmaio",
}

TEXTOS_DISTRATORES = {
    "manteiga":    "Manteiga NÃO trata queimadura: segura o calor na pele e pode causar infecção. "
                   "O correto é resfriar com pano limpo e úmido.",
    "pasta_dente": "Pasta de dente NÃO trata queimadura: irrita a pele, esconde a lesão e "
                   "favorece infecção. Use pano limpo e úmido.",
    "gelo":        "Gelo direto na pele AGRAVA a lesão (queimadura pelo frio). "
                   "Use pano limpo e úmido em temperatura ambiente.",
}

DICAS_ERRO = {
    "queimadura":  "Queimadura: use um Pano ÚMIDO. Molhe o Pano Limpo na pia (segure E por 2s).",
    "sangramento": "Sangramento: pressione o ferimento com Gaze / Pano Limpo (seco).",
    "fratura":     "Fratura: não mova a vítima. Imobilize o local com a Tala Rígida.",
    "tontura":     "Tontura: ofereça Água e mantenha a pessoa sentada ou deitada.",
    "engasgo":     "Engasgo: use as MÃOS LIVRES (largue o item com Q) e faça a manobra de Heimlich.",
    "desmaio":     "Desmaio: deite a pessoa e mantenha-a aquecida com a Manta Térmica.",
}

MSG_ETAPA = {
    "queimadura":  "Resfriou! Agora cubra a queimadura com Pano Limpo (sem apertar).",
    "sangramento": "Pressão feita! Agora fixe o curativo com a Atadura.",
    "fratura":     "Imobilizada! Agora prenda a tala com a Atadura.",
}

MSG_SUCESSO = {
    "queimadura":  "Boa! Resfriar a queimadura com pano úmido alivia a dor e limita o dano.",
    "sangramento": "Boa! Pressionar o ferimento com pano limpo ajuda a controlar o sangramento.",
    "fratura":     "Boa! Imobilizar a fratura evita lesões maiores. Nunca tente 'colocar o osso no lugar'.",
    "tontura":     "Boa! Água e repouso ajudam em casos de tontura. Ligue 192 se piorar.",
    "engasgo":     "Boa! A manobra de Heimlich (compressões no abdome) desobstrui as vias aéreas.",
    "desmaio":     "Boa! Deitar e aquecer a pessoa ajuda enquanto o SAMU não chega.",
}

DICAS_GAME_OVER = {
    "queimadura":  "Queimadura: resfrie com pano limpo e úmido e ligue 192. "
                   "Nunca use manteiga, pasta de dente ou gelo.",
    "sangramento": "Sangramento: priorize quem perde estabilidade mais rápido. "
                   "Pressione o ferimento com pano limpo e ligue 192.",
    "fratura":     "Fratura: não mova a vítima; imobilize com uma tala rígida e chame o 192.",
    "fratura_empurrada": "Fratura: NUNCA empurre ou mova uma vítima com osso quebrado! "
                         "O movimento agrava a fratura e pode ser fatal. Imobilize primeiro com a Tala Rígida.",
    "tontura":     "Tontura: sente ou deite a pessoa, ofereça água e observe. Chame o 192 se não melhorar.",
    "engasgo":     "Engasgo é a emergência mais rápida: vá direto, deixe as mãos livres e faça a manobra de "
                   "Heimlich. Comece sempre pelas vítimas que pioram mais rápido.",
    "desmaio":     "Desmaio: deite a pessoa de barriga para cima, eleve as pernas, mantenha-a aquecida e chame o 192.",
    "tempo":       "O SAMU chegou, mas ainda havia pendências. Planeje o trajeto: pegue o item certo "
                   "e atenda primeiro as vítimas que pioram mais rápido.",
}

DICAS_FASE = [
    "Dica: ligue 192 (SAMU) logo no início de qualquer emergência.",
    "Dica: em queimaduras, resfrie com água corrente/pano úmido e limpo por vários minutos.",
    "Dica: em fraturas, imobilize e não force o membro. Priorize chamar socorro.",
    "Dica: no engasgo, a manobra de Heimlich são compressões rápidas para dentro e para cima no abdome.",
    "Dica: em várias vítimas, atenda primeiro quem corre mais risco (triagem).",
]