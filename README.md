# HelpYou! 🚑

Jogo 2D top-down de primeiros socorros — Python 3.11 + Pygame.  
Estabilize as vítimas com o item certo e saia pela porta verde antes do SAMU chegar.

---

## Como rodar

```bash
pip install pygame
python main.py
```

> Sem `itens.png` o jogo funciona normalmente usando sprites desenhados por código.  
> Nenhuma outra dependência além de `pygame` e da biblioteca padrão (`math`, `random`, `array`).

---

## Controles

| Tecla | Ação |
|---|---|
| `WASD` / Setas | Mover |
| `E` / Espaço | Coletar item (toque) **ou** segurar para usar (pia 2 s / vítima 2,5 s) |
| `Q` | Largar o item da mão |
| `H` (segurar) | Guia rápido de tratamentos |
| `ESC` | Pausar (no menu: sair) |
| `Enter` | Confirmar |

---

## Regras

- A mão carrega **1 item**. **Pano Limpo + Pia = Pano Úmido** (segure E por 2 s na pia).
- **5 fases** com vários cômodos ligados por portas (paredes sólidas).
- O problema de cada vítima aparece em um **balão de texto** sobre ela. Nas fases 1–3 também aparece o ícone do item necessário.
- **Você colide com todas as vítimas** — planejar o caminho é essencial. Vítimas com fratura são especialmente importantes: empurrá-las é um erro grave.

### Vítimas

| Vítima | Queda | Tratamento *(grave = 2 etapas)* |
|---|---|---|
| Queimadura | −2,0 %/s | Pano Úmido → *(grave: Pano Limpo)* |
| Sangramento | −2,5 %/s | Pano Limpo → *(grave: Atadura)* |
| Fratura | −1,5 %/s | Tala Rígida *(sólida!)* → *(grave: Atadura)* |
| Tontura | −1,0 %/s | Garrafa de Água |
| Engasgo | −2,8 %/s | MÃOS LIVRES (largue o item com Q) → segure E 3 s |
| Desmaio | −1,3 %/s | Manta Térmica |

### Itens distratores (mitos perigosos ⚠️)

**Manteiga**, **Pasta de Dente** e **Gelo** na pele fazem mais mal do que bem.  
Usar qualquer um deles numa vítima: −10 s, combo zerado e flash vermelho.

### Pontuação

- **+100 pts** por vítima estabilizada.
- **×1,5** com 2 acertos seguidos (erro zera o combo).
- **Bônus de tempo** ao sair pela porta verde (5 pts/s restante) → até **3 estrelas** por fase.

### Agravamento (fases 3–5)

De tempos em tempos uma vítima piora: a barra cai mais rápido e aparece um `!` vermelho piscando.

---

## Estrutura do projeto

```
HelpYou!V2-V3/
│
├── main.py           ← Loop principal (60 FPS)
├── game.py           ← Máquina de estados, HUD, lógica, pontuação
├── entities.py       ← Player, Victim, Item, Station (pia), Door
├── sprites.py        ← Sprites procedurais + carregamento de itens.png
│
├── constants.py      ← Constantes de janela, cores e regras de jogo
├── texts.py          ← Todos os textos, nomes de itens/vítimas e dicas
├── sounds.py         ← SoundManager: efeitos e trilha sonora gerados por código
├── stage_configs.py  ← Configuração das 5 fases (STAGE_CONFIGS)
├── settings.py       ← Shim de compatibilidade (re-exporta os módulos acima)
│
├── itens.png         ← (opcional) spritesheet de itens (veja abaixo)
├── requirements.txt
└── README.md
```

> **Por que tantos arquivos?**  
> A V3 separa responsabilidades: constantes, textos, sons e fases têm cada um seu módulo,
> tornando fácil ajustar qualquer coisa sem tocar no loop principal.

---

## Som e trilha sonora

Todos os sons são **gerados por código** (sem arquivos externos):

| Nome | Quando toca |
|---|---|
| `pegar_item` | Ao pegar qualquer item |
| `agua` | Ao pegar especificamente a Garrafa de Água |
| `largar_item` | Ao largar o item (Q) |
| `ok` | Etapa concluída / vítima estabilizada |
| `vitima_ok` | Primeira etapa de tratamento concluída |
| `erro` | Item errado / distrator / Game Over |
| `alerta` | Vítima agravada |
| `pia` | Ruído de água na torneira (enquanto umedece o pano) |
| `porta` | Porta abre / fase concluída |
| *trilha* | Música ambiente em loop (modo dórico, 12 s, gerada no início) |

---

## `itens.png` (opcional)

Grade regular de **8 colunas × 7 linhas** com fundo branco ou transparente.  
O jogo remove o fundo das bordas, recorta no conteúdo e redimensiona para 32 × 32.

Mapeamento atual (editável em `settings.py → CELULAS_ITENS`):

| Item | Sprite esperado | Linha | Coluna |
|---|---|---|---|
| Pano Limpo | Gaze | 2 | 1 |
| Gelo | Bolsa de gelo | 4 | 1 |
| Tala Rígida | Tesoura / tala | 5 | 1 |
| Garrafa de Água | Bolsa de soro | 7 | 2 |
| Manteiga | Pote / embalagem | 3 | 4 |
| Pasta de Dente | Pomada / bisnaga | 3 | 1 |
| Atadura | Rolo de atadura | 2 | 2 |
| Manta Térmica | Folha prateada | 4 | 6 |

O **Pano Úmido** é derivado automaticamente do Pano Limpo (tingido de azul com gotas).

---

## Dicas educativas

> Em qualquer emergência real, **ligue 192 (SAMU) primeiro**.

- Queimadura: resfrie com pano limpo e úmido. Nunca use manteiga, gelo ou pasta de dente.  
- Sangramento: pressione com pano limpo até parar.  
- Fratura: não mova a vítima; imobilize com tala e aguarde o socorro.  
- Tontura: sente ou deite a pessoa e ofereça água.  
- Engasgo: manobra de Heimlich (compressões abdominais para cima e para dentro).  
- Desmaio: deite de barriga para cima, eleve as pernas, mantenha aquecida.
