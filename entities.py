# -*- coding: utf-8 -*-
"""
entities.py
-----------
Classes das entidades do HelpYou: Player, Victim, Item, Station (Pia) e Door.
Também contém desenhar_brilho(): brilho amarelo pulsante nos interativos.

Novidades:
  - Station.desenhar() tem animação de água com gotinhas a cair da torneira
  - Victim.desenhar() mostra balão com DESC_VITIMA (problema descrito) + item dica
  - NPCs podem ser empurrados pelo Player (respeitando paredes/móveis/outros NPCs);
    empurrar uma vítima com fratura não estabilizada agrava a lesão até matá-la.
  - Item mostra pop-up com nome ao se aproximar (via argumento externo)
"""
import math
import random
import pygame

from constants import (AREA_JOGO, VEL_PLAYER, DECAY, VERDE, VERMELHO,
                       AMARELO_BRILHO, LARANJA, BRANCO, ETAPAS, ETAPAS_GRAVE, MAO_VAZIA)
from texts import NOMES_ITEM, DESC_VITIMA


# ----------------------------------------------------------------------------
# BRILHO PULSANTE
# ----------------------------------------------------------------------------
def desenhar_brilho(tela, rect, t, raio_extra=8):
    """Desenha um brilho amarelo cujo raio/alfa pulsam com uma onda senoidal."""
    onda  = (math.sin(t * 4.0) + 1.0) / 2.0
    raio  = int(max(rect.w, rect.h) / 2 + raio_extra + 5 * onda)
    alfa  = int(55 + 110 * onda)
    s = pygame.Surface((raio * 2, raio * 2), pygame.SRCALPHA)
    pygame.draw.circle(s, (*AMARELO_BRILHO, alfa), (raio, raio), raio)
    pygame.draw.circle(s, (255, 246, 160, min(255, alfa + 40)), (raio, raio), int(raio * 0.62))
    tela.blit(s, (rect.centerx - raio, rect.centery - raio))


def _sombra(tela, cx, cy, w=26, h=10):
    """Sombra elíptica sob personagens/itens."""
    s = pygame.Surface((w, h), pygame.SRCALPHA)
    pygame.draw.ellipse(s, (0, 0, 0, 70), (0, 0, w, h))
    tela.blit(s, (cx - w // 2, cy - h // 2))


# ----------------------------------------------------------------------------
# PLAYER
# ----------------------------------------------------------------------------
class Player:
    """Jogador (socorrista de camisa azul). Carrega no máximo 1 item."""

    def __init__(self, x, y):
        self.pos      = pygame.Vector2(x, y)
        self.rect     = pygame.Rect(0, 0, 20, 20)
        self.rect.center = (round(x), round(y))
        self.direcao  = "baixo"
        self.item     = None
        self.anim     = 0.0
        self.movendo  = False

    def mover(self, dt, teclas, solidos, vitimas=None):
        """
        Move com colisão por eixo contra os obstáculos estáticos 'solidos'
        e empurra as vítimas em 'vitimas' quando o jogador encosta nelas.
        Retorna a lista de vítimas empurradas neste frame.
        """
        empurrados = []
        dx = int(teclas[pygame.K_d] or teclas[pygame.K_RIGHT]) \
           - int(teclas[pygame.K_a] or teclas[pygame.K_LEFT])
        dy = int(teclas[pygame.K_s] or teclas[pygame.K_DOWN]) \
           - int(teclas[pygame.K_w] or teclas[pygame.K_UP])
        vet = pygame.Vector2(dx, dy)
        self.movendo = vet.length_squared() > 0
        if not self.movendo:
            self.anim = 0.0
            return empurrados
        vet = vet.normalize()
        if abs(vet.x) >= abs(vet.y):
            self.direcao = "direita" if vet.x > 0 else "esquerda"
        else:
            self.direcao = "baixo" if vet.y > 0 else "cima"
        self.anim += dt * 9.0

        metade = self.rect.w // 2
        lista_vitimas = vitimas or []

        # --- eixo X ---
        self.pos.x += vet.x * VEL_PLAYER * dt
        self.pos.x = max(AREA_JOGO.left + metade, min(AREA_JOGO.right - metade, self.pos.x))
        self.rect.centerx = round(self.pos.x)
        for s in solidos:
            if self.rect.colliderect(s):
                if vet.x > 0:
                    self.rect.right = s.left
                elif vet.x < 0:
                    self.rect.left  = s.right
                self.pos.x = self.rect.centerx

        for v in lista_vitimas:
            if v.solido and self.rect.colliderect(v.rect):
                empurrao_x = (self.rect.right - v.rect.left) if vet.x > 0 else (self.rect.left - v.rect.right)
                outros_solidos = list(solidos) + [o.rect for o in lista_vitimas if o is not v and o.solido]
                v.empurrar(empurrao_x, 0, outros_solidos)
                if vet.x > 0:
                    self.rect.right = v.rect.left
                elif vet.x < 0:
                    self.rect.left = v.rect.right
                self.pos.x = self.rect.centerx
                if v not in empurrados:
                    empurrados.append(v)

        # --- eixo Y ---
        self.pos.y += vet.y * VEL_PLAYER * dt
        self.pos.y = max(AREA_JOGO.top + metade, min(AREA_JOGO.bottom - metade, self.pos.y))
        self.rect.centery = round(self.pos.y)
        for s in solidos:
            if self.rect.colliderect(s):
                if vet.y > 0:
                    self.rect.bottom = s.top
                elif vet.y < 0:
                    self.rect.top    = s.bottom
                self.pos.y = self.rect.centery

        for v in lista_vitimas:
            if v.solido and self.rect.colliderect(v.rect):
                empurrao_y = (self.rect.bottom - v.rect.top) if vet.y > 0 else (self.rect.top - v.rect.bottom)
                outros_solidos = list(solidos) + [o.rect for o in lista_vitimas if o is not v and o.solido]
                v.empurrar(0, empurrao_y, outros_solidos)
                if vet.y > 0:
                    self.rect.bottom = v.rect.top
                elif vet.y < 0:
                    self.rect.top = v.rect.bottom
                self.pos.y = self.rect.centery
                if v not in empurrados:
                    empurrados.append(v)

        return empurrados

    def desenhar(self, tela, frames, minis):
        """Desenha o player e o item que ele está segurando."""
        passo = int(self.anim) % 2 if self.movendo else 0
        _sombra(tela, self.rect.centerx, self.rect.bottom - 1)
        tela.blit(frames[(self.direcao, passo)],
                  (self.rect.centerx - 16, self.rect.centery - 20))
        if self.item is not None:
            mini = minis[self.item]
            tela.blit(mini, (self.rect.centerx + 5, self.rect.centery - 6))


# ----------------------------------------------------------------------------
# VÍTIMA
# ----------------------------------------------------------------------------
class Victim:
    """
    Vítima com barra de estabilidade que cai com o tempo.

    Pode exigir VÁRIAS ETAPAS (itens em sequência).

    Colisão e empurrão:
      - Todas as vítimas têm colisão física e podem ser empurradas pelo player.
      - Caso a vítima tenha fratura ('fratura') e ainda não esteja estabilizada,
        empurrá-la agrava criticamente a lesão e pode matá-la.
    """

    def __init__(self, tipo, x, y, grave=False):
        self.tipo   = tipo
        self.grave  = grave
        self.pos    = pygame.Vector2(x, y)
        self.rect   = pygame.Rect(0, 0, 28, 28)
        self.rect.center = (x, y)
        self.estab  = 100.0
        self.estabilizada = False
        self.fase   = random.random() * 6.28
        # Sequência de itens exigida
        if grave and tipo in ETAPAS_GRAVE:
            self.etapas = list(ETAPAS_GRAVE[tipo])
        else:
            self.etapas = list(ETAPAS[tipo])
        self.etapa      = 0
        self.mult_decay = 1.0
        self.alerta     = 0.0
        self.empurrada_tempo = 0.0

    @property
    def solido(self):
        """Todas as vítimas têm caixa de colisão empurrável."""
        return True

    @property
    def necessario(self):
        """Item (ou MAO_VAZIA) exigido na etapa atual."""
        return self.etapas[min(self.etapa, len(self.etapas) - 1)]

    def empurrar(self, dx, dy, solidos):
        """Desloca a vítima respeitando os limites do piso e obstáculos sólidos."""
        metade_x = self.rect.w // 2
        metade_y = self.rect.h // 2

        if dx != 0:
            self.pos.x += dx
            self.pos.x = max(AREA_JOGO.left + metade_x, min(AREA_JOGO.right - metade_x, self.pos.x))
            self.rect.centerx = round(self.pos.x)
            for s in solidos:
                if self.rect.colliderect(s):
                    if dx > 0:
                        self.rect.right = s.left
                    elif dx < 0:
                        self.rect.left = s.right
                    self.pos.x = self.rect.centerx

        if dy != 0:
            self.pos.y += dy
            self.pos.y = max(AREA_JOGO.top + metade_y, min(AREA_JOGO.bottom - metade_y, self.pos.y))
            self.rect.centery = round(self.pos.y)
            for s in solidos:
                if self.rect.colliderect(s):
                    if dy > 0:
                        self.rect.bottom = s.top
                    elif dy < 0:
                        self.rect.top = s.bottom
                    self.pos.y = self.rect.centery

    def atualizar(self, dt):
        if self.alerta > 0:
            self.alerta = max(0.0, self.alerta - dt)
        if not self.estabilizada:
            self.estab = max(0.0, self.estab - DECAY[self.tipo] * self.mult_decay * dt)

    def desenhar(self, tela, sprite, icone, icone_ok, t, dica=None,
                 icone_alerta=None, fonte_desc=None):
        """
        Renderiza a vítima.

        'dica'      = Surface do item necessário (primeiras fases).
        'fonte_desc'= Fonte pequena para exibir DESC_VITIMA sobre ela.
        """
        cx, cy = self.rect.center
        _sombra(tela, cx, self.rect.bottom - 1)
        tela.blit(sprite, (cx - 16, cy - 20))

        # Ícone flutuante (balança com seno)
        flut = math.sin(t * 3.0 + self.fase) * 3
        ic   = icone_ok if self.estabilizada else icone
        tela.blit(ic, (cx - 14, cy - 54 + flut))

        # ---- Balão com descrição do problema + item dica ----
        if not self.estabilizada:
            desc = DESC_VITIMA.get(self.tipo, "")
            if fonte_desc and desc:
                txt_surf = fonte_desc.render(desc, True, (20, 20, 30))
                tw, th   = txt_surf.get_size()
                # largura do balão: maior entre texto e item (28px)
                bal_w = max(tw + 10, 36)
                bal_h = th + 6
                bal_x = cx - bal_w // 2
                bal_y = cy - 80 + int(flut)
                bal_r = pygame.Rect(bal_x, bal_y, bal_w, bal_h)
                pygame.draw.rect(tela, (245, 245, 250), bal_r, border_radius=6)
                pygame.draw.rect(tela, (60, 70, 110), bal_r, 2, border_radius=6)
                tela.blit(txt_surf, (bal_x + (bal_w - tw) // 2, bal_y + 3))

            # Item dica (ícone do item necessário) — logo abaixo do balão
            if dica is not None:
                dica_x = cx + 12
                dica_y = cy - 60 + int(flut)
                dica_r = pygame.Rect(dica_x, dica_y, 28, 28)
                pygame.draw.rect(tela, (245, 245, 250), dica_r, border_radius=7)
                pygame.draw.rect(tela, (60, 70, 110), dica_r, 2, border_radius=7)
                tela.blit(dica, dica.get_rect(center=dica_r.center))

        # Alerta de agravamento
        if self.alerta > 0 and icone_alerta is not None and int(t * 6) % 2 == 0:
            tela.blit(icone_alerta, (cx - 44, cy - 52 + flut))

        # Mini barra de estabilidade
        pygame.draw.rect(tela, (20, 20, 28), (cx - 19, cy + 17, 38, 7), border_radius=2)
        if self.estabilizada:
            cor = VERDE
        elif self.estab > 50:
            cor = (240, 200, 60)
        else:
            cor = VERMELHO
        larg = int(36 * self.estab / 100.0)
        if larg > 0:
            pygame.draw.rect(tela, cor, (cx - 18, cy + 18, larg, 5), border_radius=2)

        # Pontinhos das etapas
        n = len(self.etapas)
        if n > 1:
            for i in range(n):
                px   = cx - (n - 1) * 5 + i * 10
                feito = self.estabilizada or i < self.etapa
                pygame.draw.circle(tela, VERDE if feito else (40, 44, 60), (px, cy + 30), 4)
                pygame.draw.circle(tela, BRANCO, (px, cy + 30), 4, 1)


# ----------------------------------------------------------------------------
# ITEM
# ----------------------------------------------------------------------------
class Item:
    """Item no chão que pode ser coletado."""

    def __init__(self, tipo, x, y):
        self.tipo = tipo
        self.rect = pygame.Rect(0, 0, 28, 28)
        self.rect.center = (x, y)
        self.fase = random.random() * 6.28

    def desenhar(self, tela, sprite, t):
        flut = math.sin(t * 3.0 + self.fase) * 2
        _sombra(tela, self.rect.centerx, self.rect.centery + 13, 22, 8)
        tela.blit(sprite, (self.rect.centerx - 16, self.rect.centery - 16 + flut))

    def desenhar_popup_nome(self, tela, fonte):
        """Exibe o nome do item em um pequeno rótulo acima dele."""
        nome = NOMES_ITEM.get(self.tipo, self.tipo)
        txt  = fonte.render(nome, True, (20, 20, 20))
        tw, th = txt.get_size()
        pad = 8
        r = pygame.Rect(self.rect.centerx - tw // 2 - pad,
                        self.rect.top - th - pad - 4,
                        tw + pad * 2, th + pad)
        pygame.draw.rect(tela, AMARELO_BRILHO, r, border_radius=8)
        pygame.draw.rect(tela, (120, 90, 0), r, 2, border_radius=8)
        tela.blit(txt, (r.x + pad, r.y + pad // 2))


# ----------------------------------------------------------------------------
# PIA (STATION)
# ----------------------------------------------------------------------------
class Station:
    """
    Pia: Pano Limpo + Pia (segurar E por 2,0s) = Pano Úmido.

    Animação de água:
      - Enquanto ativa (player está umedecendo o pano), gotas animadas caem da
        torneira com velocidade e posição ligeiramente aleatórias.
      - Um fio contínuo de água é desenhado quando está fluindo.
    """

    # Pool de partículas de água por instância
    _MAX_GOTAS = 8

    def __init__(self, rect):
        self.rect   = pygame.Rect(rect)
        # Partículas: [x, y, vy, alfa]
        self._gotas: list[list[float]] = []
        self._timer = 0.0

    def atualizar(self, dt, ativa):
        """Atualiza as partículas de água. Chame a cada frame se ativa."""
        if not ativa:
            self._gotas.clear()
            return
        # Gera novas gotas
        self._timer += dt
        if self._timer > 0.07 and len(self._gotas) < self._MAX_GOTAS:
            self._timer = 0.0
            ox = random.uniform(-2, 2)
            self._gotas.append([
                self.rect.centerx + ox,  # x
                self.rect.y + 15,        # y (saída da torneira)
                random.uniform(60, 110), # velocidade vertical (px/s)
                255,                     # alfa inicial
            ])
        # Atualiza e remove gotas que saíram da bacia
        bacia_bottom = self.rect.bottom - 4
        novas = []
        for g in self._gotas:
            g[1] += g[2] * dt
            g[3]  = max(0, g[3] - 400 * dt)
            if g[1] < bacia_bottom and g[3] > 0:
                novas.append(g)
        self._gotas = novas

    def desenhar(self, tela, ativa=False):
        r = self.rect
        # Sombra
        pygame.draw.rect(tela, (0, 0, 0), r.move(3, 4), border_radius=5)
        # Corpo da pia
        pygame.draw.rect(tela, (190, 200, 212), r, border_radius=5)
        pygame.draw.rect(tela, (235, 240, 248), (r.x, r.y, r.w, 7), border_radius=5)
        # Bacia
        bacia = r.inflate(-16, -16)
        bacia.y += 3
        cor_agua = (86, 160, 220) if ativa else (86, 128, 172)
        pygame.draw.rect(tela, cor_agua, bacia, border_radius=7)
        pygame.draw.rect(tela, (60, 98, 140), bacia, 2, border_radius=7)
        # Torneira
        pygame.draw.rect(tela, (150, 155, 168), (r.centerx - 3, r.y + 3, 6, 12), border_radius=2)
        pygame.draw.rect(tela, (150, 155, 168), (r.centerx - 8, r.y + 3, 16, 4), border_radius=2)

        if ativa:
            # Fio de água contínuo
            pygame.draw.rect(tela, (140, 210, 255), (r.centerx - 1, r.y + 15, 3, 10))
            # Partículas de gota
            for g in self._gotas:
                s = pygame.Surface((4, 6), pygame.SRCALPHA)
                pygame.draw.ellipse(s, (120, 200, 255, int(g[3])), (0, 0, 4, 6))
                tela.blit(s, (int(g[0]) - 2, int(g[1]) - 3))
            # Ondinha na bacia
            ondas_x = r.centerx - 8
            ondas_y = bacia.y + 4
            pygame.draw.arc(tela, (160, 220, 255),
                            (ondas_x, ondas_y, 16, 6), 0, math.pi, 2)


# ----------------------------------------------------------------------------
# PORTA
# ----------------------------------------------------------------------------
class Door:
    """Porta verde de saída: só abre quando todas as vítimas estão estabilizadas."""

    def __init__(self, rect):
        self.rect   = pygame.Rect(rect)
        self.aberta = False

    @property
    def gatilho(self):
        """Área em que o player precisa encostar para sair."""
        return self.rect.inflate(30, 0)

    def desenhar(self, tela, t):
        r = self.rect
        if self.aberta:
            onda  = (math.sin(t * 5.0) + 1) / 2
            cor   = (60 + int(40 * onda), 220, 100)
            borda = (20, 120, 60)
        else:
            cor   = (58, 96, 72)
            borda = (30, 50, 40)
        pygame.draw.rect(tela, borda, r.inflate(6, 6), border_radius=3)
        pygame.draw.rect(tela, cor, r, border_radius=3)
        pygame.draw.rect(tela, borda, (r.x + 3, r.y + 6, r.w - 6, r.h - 12), 1)
        if not self.aberta:
            pygame.draw.rect(tela, (200, 200, 90), (r.centerx - 4, r.centery - 3, 8, 7))
            pygame.draw.arc(tela, (200, 200, 90),
                            (r.centerx - 4, r.centery - 9, 8, 10), 0, math.pi, 2)
        else:
            pygame.draw.polygon(tela, BRANCO, [
                (r.centerx - 4, r.centery - 6),
                (r.centerx + 4, r.centery),
                (r.centerx - 4, r.centery + 6),
            ])