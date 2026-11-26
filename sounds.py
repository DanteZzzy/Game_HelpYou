# -*- coding: utf-8 -*-
"""
sounds.py
---------
Geração e gerenciamento de sons do HelpYou.

Contém:
  - SoundManager : singleton de fácil acesso
  - Funções de geração procedural de amostras (sem dependência de arquivo)
  - Música de fundo (loop gerado por código com notas em modo dórico)
"""
import math
import array
import random
import pygame

# ----------------------------------------------------------------------------
# GERAÇÃO DE AMOSTRAS
# ----------------------------------------------------------------------------

def _amostras(freq, dur, vol=0.35, forma="seno", freq_fim=None):
    """Gera amostras 16-bit (array) de um tom com envelope de volume."""
    taxa, _, canais = pygame.mixer.get_init()
    n = int(taxa * dur)
    dados = array.array("h")
    fase = 0.0
    ataque = max(1.0, 0.01 * taxa)
    for i in range(n):
        prog = i / n
        f = freq if freq_fim is None else freq + (freq_fim - freq) * prog
        fase += 2 * math.pi * f / taxa
        onda = math.sin(fase)
        if forma == "quadrada":
            onda = 1.0 if onda >= 0 else -1.0
        env = min(1.0, i / ataque) * (1.0 - prog)
        amostra = int(32767 * vol * onda * env)
        for _ in range(canais):
            dados.append(amostra)
    return dados


def _amostras_agua(dur=0.6, vol=0.24):
    """Gera ruído contínuo de água corrente para a torneira da pia."""
    taxa, _, canais = pygame.mixer.get_init()
    n = int(taxa * dur)
    dados = array.array("h")
    prev = 0.0
    for i in range(n):
        prog = i / n
        # envelope suave nas pontas para permitir loop sem cliques
        env = min(prog * 12, 1.0) * min((1.0 - prog) * 12, 1.0)
        ruido = random.uniform(-1.0, 1.0)
        # filtro passa-baixa simples (suaviza o ruído para soar como água)
        suave = prev * 0.58 + ruido * 0.42
        prev = suave
        amostra = int(32767 * vol * suave * env)
        for _ in range(canais):
            dados.append(amostra)
    return dados


def _gerar_trilha(dur=12.0, vol=0.12):
    """
    Gera uma trilha sonora em loop baseada em modo dórico (Ré dórico).
    Alterna acordes e uma melodia simples usando ondas senoidais.
    Retorna array de amostras 16-bit.
    """
    taxa, _, canais = pygame.mixer.get_init()
    n = int(taxa * dur)
    dados = array.array("h", [0] * n * canais)

    # Notas do modo dórico em Ré (Hz)
    notas = {
        "D3": 146.83, "E3": 164.81, "F3": 174.61, "G3": 196.00,
        "A3": 220.00, "B3": 246.94, "C4": 261.63, "D4": 293.66,
        "E4": 329.63, "F4": 349.23, "G4": 392.00, "A4": 440.00,
    }

    # Padrão de acordes (cada acorde dura 3s)
    acordes = [
        ["D3", "F3", "A3"],   # Dm
        ["G3", "B3", "D4"],   # G
        ["C4", "E4", "G4"],   # C
        ["A3", "C4", "E4"],   # Am
    ]

    # Melodia sobre os acordes (notas e durações em beats de 0.75s)
    melodia = [
        ("D4", 0.75), ("E4", 0.75), ("F4", 0.75), ("G4", 0.75),
        ("A4", 1.5),  ("G4", 0.75), ("F4", 0.75),
        ("E4", 0.75), ("D4", 0.75), ("E4", 1.5),  ("F4", 1.5),
    ]

    def _misturar(dados, freq, t_ini, t_fim, v, forma="seno"):
        """Mistura um tom nos dados existentes."""
        i0 = int(t_ini * taxa)
        i1 = min(n, int(t_fim * taxa))
        fase = 0.0
        for i in range(i0, i1):
            prog = (i - i0) / max(1, i1 - i0)
            fase += 2 * math.pi * freq / taxa
            onda = math.sin(fase)
            if forma == "quadrada":
                onda = 1.0 if onda >= 0 else -0.6
            env = min(prog * 8, 1.0) * min((1.0 - prog) * 8, 1.0)
            amostra = int(32767 * v * onda * env)
            for c in range(canais):
                idx = i * canais + c
                dados[idx] = max(-32767, min(32767, dados[idx] + amostra))

    # Adiciona acordes em background (suave)
    acorde_dur = 3.0
    for idx_a, acorde in enumerate(acordes):
        t0 = idx_a * acorde_dur
        t1 = t0 + acorde_dur
        for nota in acorde:
            _misturar(dados, notas[nota], t0, t1, vol * 0.4)

    # Melodia sobre os acordes
    t_mel = 0.0
    for nota, dur_nota in melodia:
        _misturar(dados, notas[nota], t_mel, t_mel + dur_nota, vol * 0.75)
        t_mel += dur_nota

    return dados


# ----------------------------------------------------------------------------
# GERENCIADOR DE SONS
# ----------------------------------------------------------------------------

class SoundManager:
    """
    Centraliza criação e reprodução de sons.

    Uso:
        sm = SoundManager()
        sm.tocar("ok")
        sm.iniciar_pia()
        sm.parar_pia()
        sm.iniciar_musica()
        sm.parar_musica()
    """

    def __init__(self):
        self._sons: dict[str, pygame.mixer.Sound] = {}
        self._musica: pygame.mixer.Sound | None = None
        self._canal_musica: pygame.mixer.Channel | None = None
        self._canal_pia: pygame.mixer.Channel | None = None
        self._inicializado = False
        self._inicializar()

    def _inicializar(self):
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(22050, -16, 1, 512)
            self._criar_sons()
            self._inicializado = True
        except Exception as exc:
            print("[HelpYou] Áudio indisponível (%s). Jogo seguirá sem som." % exc)

    def _criar_sons(self):
        s = self._sons

        # -- Efeitos sonoros --
        s["ok"]     = pygame.mixer.Sound(buffer=_amostras(1320, 0.16, 0.30))
        s["erro"]   = pygame.mixer.Sound(buffer=_amostras(150, 0.38, 0.40, "quadrada", 95))
        s["pegar_item"]  = pygame.mixer.Sound(buffer=_amostras(660, 0.07, 0.25))
        s["largar_item"] = pygame.mixer.Sound(buffer=_amostras(440, 0.07, 0.18))
        s["alerta"] = pygame.mixer.Sound(buffer=_amostras(520, 0.25, 0.30, "quadrada", 380))
        s["pia"]    = pygame.mixer.Sound(buffer=_amostras_agua(0.6, 0.24))
        # Som composto: porta abrindo (3 notas)
        porta = _amostras(660, 0.10, 0.30)
        porta.extend(_amostras(880, 0.10, 0.30))
        porta.extend(_amostras(1320, 0.18, 0.30))
        s["porta"] = pygame.mixer.Sound(buffer=porta)
        # Interação com vítima (toque)
        s["vitima_ok"]  = pygame.mixer.Sound(buffer=_amostras(880, 0.12, 0.28))
        # Pegar garrafa de água
        s["agua"]   = pygame.mixer.Sound(buffer=_amostras(740, 0.09, 0.22))

        # -- Trilha sonora (canal dedicado, em loop) --
        try:
            trilha = _gerar_trilha(12.0, 0.12)
            self._musica = pygame.mixer.Sound(buffer=trilha)
            self._musica.set_volume(0.25)
        except Exception as exc:
            print("[HelpYou] Trilha não gerada: %s" % exc)
            self._musica = None

    # ------------------------------------------------------------------ API
    def tocar(self, nome: str):
        """Toca o efeito sonoro 'nome'. Silencioso se o som não existir."""
        som = self._sons.get(nome)
        if som:
            som.play()

    def iniciar_pia(self):
        """Inicia o som contínuo de água da torneira enquanto umedece o pano."""
        som = self._sons.get("pia")
        if som is None:
            return
        try:
            if self._canal_pia is None or not self._canal_pia.get_busy():
                self._canal_pia = som.play(loops=-1)
        except Exception:
            pass

    def parar_pia(self):
        """Para o som contínuo de água da torneira."""
        if self._canal_pia is not None:
            try:
                self._canal_pia.stop()
            except Exception:
                pass
            self._canal_pia = None

    def iniciar_musica(self):
        """Inicia a trilha sonora em loop (canal dedicado)."""
        if self._musica is None:
            return
        try:
            self._canal_musica = self._musica.play(loops=-1)
        except Exception:
            pass

    def parar_musica(self):
        """Para a trilha sonora."""
        if self._canal_musica:
            try:
                self._canal_musica.stop()
            except Exception:
                pass
            self._canal_musica = None

    def definir_volume_musica(self, vol: float):
        """Ajusta o volume da trilha (0.0 a 1.0)."""
        if self._musica:
            self._musica.set_volume(max(0.0, min(1.0, vol)))