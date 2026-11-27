# HelpYou! 🚑

Jogo 2D *top-down* educativo de primeiros socorros desenvolvido em **Python 3.11 + Pygame**.  
Diagnostique cada emergência, prepare ou colete o item correto, estabilize todas as vítimas e saia pela **porta verde** antes que o SAMU chegue.

---

## 📋 Sumário

- [Como executar](#-como-executar)
- [Controles](#-controles)
- [Mecânicas e Regras](#-mecânicas-e-regras)
- [Guia de Vítimas e Tratamentos](#-guia-de-vítimas-e-tratamentos)
- [Itens Distratores (Mitos Perigosos)](#-itens-distratores-mitos-perigosos)
- [Sistema de Pontuação e Fases](#-sistema-de-pontuação-e-fases)
- [Arquitetura do Projeto](#-arquitetura-do-projeto)
- [Áudio Procedural](#-áudio-procedural)
- [Spritesheet Opcional (`itens.png`)](#-spritesheet-opcional-itenspng)
- [Uso de Inteligência Artificial no Desenvolvimento](#-uso-de-inteligência-artificial-no-desenvolvimento)
- [Aviso Educativo](#-aviso-educativo)

---

## 🚀 Como executar

1. Clone o repositório e entre na pasta do projeto:
   ```bash
   git clone https://github.com/DanteZzzy/Game_HelpYou.git
   cd Game_HelpYou
   ```

2. Instale a dependência (`pygame` / `pygame-ce`):
   ```bash
   pip install -r requirements.txt
   ```

3. Inicie o jogo:
   ```bash
   python main.py
   ```

> **Nota:** O jogo não depende de arquivos externos de imagem ou áudio para rodar. Caso `itens.png` não esteja presente na pasta raiz, todos os sprites são gerados automaticamente por código.

---

## 🎮 Controles

| Tecla | Ação |
|---|---|
| `W` `A` `S` `D` ou `Setas` | Movimentar o socorrista |
| `E` ou `Espaço` | Coletar item (toque) **ou** segurar para interagir (pia: `2,0 s` / vítima: `2,5 s`–`3,0 s`) |
| `Q` | Largar o item atual no chão |
| `H` *(segurar)* | Abrir o guia rápido de tratamentos durante a partida |
| `ESC` | Pausar partida (ou sair no menu principal) |
| `Enter` | Confirmar / avançar telas |

---

## ⚙️ Mecânicas e Regras

- **Inventário de 1 espaço:** O jogador carrega apenas **1 item por vez**. Para pegar outro ou realizar procedimentos com as mãos livres, largue o item atual com `Q`.
- **Preparo na pia:** Segure `E` na pia enquanto segura um **Pano Limpo** por `2,0 s` (com animação e som contínuo de água corrente) para transformá-lo em **Pano Úmido**.
- **Identificação visual:** Cada vítima exibe um balão descrevendo a lesão e um ícone flutuante. Nas **Fases 1 a 3**, um ícone auxiliar também indica o item necessário.
- **Colisão e empurrão nos NPCs:**
  - Todas as vítimas possuem colisão física e **podem ser empurradas** para abrir passagem.
  - **Perigo crítico em fraturas:** Empurrar uma vítima com **osso fraturado** antes de estabilizá-la drena rapidamente sua estabilidade e **causa o óbito da vítima (Game Over)**.
- **Agravamento dinâmico (Fases 3 a 5):** Periodicamente, uma vítima não estabilizada piora, acelerando a perda de estabilidade e exibindo um alerta `!` piscante.

---

## 🩺 Guia de Vítimas e Tratamentos

| Emergência | Queda base | Tratamento padrão | Caso Grave *(2 etapas)* | Tempo de ação |
|---|---|---|---|---|
| **Queimadura** | `−2,0 %/s` | **Pano Úmido** *(Pano Limpo + Pia)* | `1.` Pano Úmido → `2.` Pano Limpo | `2,5 s` |
| **Sangramento** | `−2,5 %/s` | **Pano Limpo** *(seco)* | `1.` Pano Limpo → `2.` Atadura | `2,5 s` |
| **Fratura** | `−1,5 %/s` | **Tala Rígida** *(não empurre!)* | `1.` Tala Rígida → `2.` Atadura | `2,5 s` |
| **Tontura** | `−1,0 %/s` | **Garrafa de Água** | — | `2,5 s` |
| **Engasgo** | `−2,8 %/s` | **Mãos Livres** *(Manobra de Heimlich)* | — | `3,0 s` |
| **Desmaio** | `−1,3 %/s` | **Manta Térmica** | — | `2,5 s` |

---

## ⚠️ Itens Distratores (Mitos Perigosos)

Espalhados pelos cenários existem itens que representam práticas populares incorretas e prejudiciais em queimaduras:

- **Manteiga** — retém calor na pele e favorece infecções.
- **Pasta de Dente** — irrita o tecido lesionado e mascara a gravidade.
- **Gelo direto** — provoca queimadura térmica pelo frio.

> **Penalidade:** Aplicar qualquer distrator em uma vítima remove **10 segundos** do relógio do SAMU, zera o multiplicador de combo e dispara um alerta visual/sonoro.

---

## 🏆 Sistema de Pontuação e Fases

O jogo conta com **5 fases progressivas** (*Cozinha e Sala*, *Casa Térrea*, *Apartamento*, *Escritório* e *Casa Grande*):

- **+100 pontos** por vítima estabilizada.
- **Combo (`×1,5`):** Ativado a partir de **2 atendimentos corretos seguidos** sem erros.
- **Bônus de tempo:** **+5 pontos** por segundo restante ao cruzar a **porta verde** após estabilizar todas as vítimas.
- **Classificação por estrelas:** Até **3 estrelas** por fase conforme o tempo restante ao concluir o resgate (`≥ 40%` = 3★, `≥ 20%` = 2★, `< 20%` = 1★).

---

## 🗂️ Arquitetura do Projeto

```text
HelpYou!V2-V3/
│
├── main.py           # Ponto de entrada, inicialização do mixer e loop principal (60 FPS)
├── game.py           # Máquina de estados, HUD, física de empurrão, pontuação e renderização
├── entities.py       # Entidades: Player, Victim, Item, Station (pia) e Door (porta)
├── sprites.py        # Geração procedural de sprites/ícones e recorte de spritesheet
│
├── constants.py      # Dimensões de tela, cores, regras clínicas e taxas de decaimento
├── texts.py          # Textos da interface, nomes, mensagens educativas e dicas
├── sounds.py         # SoundManager: efeitos sonoros, água e trilha em loop
├── stage_configs.py  # Layout de cômodos, paredes, móveis, vítimas e itens das 5 fases
├── settings.py       # Módulo agregador para compatibilidade de importações
│
├── itens.png         # (Opcional) Spritesheet customizada de itens
├── requirements.txt  # Dependências do projeto
└── README.md         # Documentação
```

---

## 🔊 Áudio Procedural

Todo o áudio do jogo é sintetizado em tempo real via `array` + `math` no módulo `sounds.py`, sem depender de arquivos `.wav` ou `.ogg`:

| Identificador | Evento |
|---|---|
| `pegar_item` / `agua` | Coleta de itens (com timbre dedicado para a garrafa de água) |
| `largar_item` | Soltar item no chão (`Q`) |
| `pia` | Ruído branco filtrado em loop contínuo enquanto a torneira está aberta |
| `vitima_ok` / `ok` | Conclusão de etapa intermediária ou estabilização completa |
| `alerta` | Agravamento de vítima ou empurrão em vítima com fratura |
| `erro` | Uso de item incorreto, distrator ou Game Over |
| `porta` | Abertura da porta de saída e conclusão de fase |
| *Trilha sonora* | Loop ambiente de 12 segundos em modo **Ré dórico** |

---

## 🎨 Spritesheet Opcional (`itens.png`)

Caso deseje usar arte própria para os itens, adicione um arquivo `itens.png` na raiz com grade regular de **8 colunas × 7 linhas** (fundo branco ou transparente). O jogo recorta automaticamente cada célula conforme `CELULAS_ITENS` em `settings.py`:

| Item | Linha | Coluna |
|---|---|---|
| Pano Limpo | 2 | 1 |
| Atadura | 2 | 2 |
| Pasta de Dente | 3 | 1 |
| Manteiga | 3 | 4 |
| Gelo | 4 | 1 |
| Manta Térmica | 4 | 6 |
| Tala Rígida | 5 | 1 |
| Garrafa de Água | 7 | 2 |

> O **Pano Úmido** é gerado dinamicamente aplicando tonalidade azulada e gotas sobre o sprite do **Pano Limpo**.

---

## 🤖 Uso de Inteligência Artificial no Desenvolvimento

Em conformidade com as diretrizes acadêmicas do projeto, diferentes ferramentas de Inteligência Artificial foram empregadas como apoio em etapas específicas do ciclo de desenvolvimento:

- **Claude:** Utilizado na construção inicial do protótipo do jogo, incluindo a geração base dos sprites procedurais e a estruturação das mecânicas principais de gameplay e primeiros socorros.
- **Gemini:** Empregado na implementação de melhorias funcionais e refinamentos de jogabilidade, como o áudio contínuo da torneira, ajustes de colisão no mapa, física de empurrão nos NPCs com penalidade em casos de fratura e revisão da documentação.
- **Antigravity:** Utilizado na organização e modularização da arquitetura do projeto, separando responsabilidades entre lógica de jogo, entidades, configurações de fases, áudio e constantes.

---

## 🚑 Aviso Educativo

Este jogo tem finalidade **educativa e de conscientização** sobre noções básicas de primeiros socorros e triagem.  
**Em qualquer emergência real, acione imediatamente o SAMU pelo telefone `192` (ou o Corpo de Bombeiros pelo `193`).**