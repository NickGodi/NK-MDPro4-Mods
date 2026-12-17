# Mods NK para MDPro4

Mods para **duelos locais contra a IA**, no motor **YGOPro** do MDPro4 1.0.9 para Windows. Não são para duelos online nem para o motor Master Duel.

| Mod | Download | O que faz |
| --- | --- | --- |
| NK Auto Batalha 0.2.11 | [Baixar ZIP](https://raw.githubusercontent.com/NickGodi/NK-MDPro4-Mods/main/NK-Auto-Batalha-0.2.11.zip) | Automatiza a fase de batalha. Use a engrenagem para mudar a prioridade de ATK ou o idioma. |
| NK Correções 0.2.5 | [Baixar ZIP](https://raw.githubusercontent.com/NickGodi/NK-MDPro4-Mods/main/NK-Correcoes-0.2.5.zip) | Ajusta o duplo clique e algumas seleções, e encerra o primeiro turno quando não há outra jogada legal. No painel **NK**, use **Idioma**. |
| Zona Central v2 | [Baixar gerador Python](https://raw.githubusercontent.com/NickGodi/NK-MDPro4-Mods/main/Zona-Central-v2.py) | Prioriza o centro ao posicionar cartas. Sem painel de jogo. |

## Instalação

1. Feche o jogo. É necessário já ter o BepInEx IL2CPP instalado.
2. Para os ZIPs, extraia a pasta `BepInEx` na raiz do MDPro4, mantendo a estrutura. Para o Auto Batalha, coloque também `NK-AUTO-BATALHA-YGOPRO.txt` ao lado de `MDPro4.exe`. Depois reabra o jogo.
3. Para a Zona Central, use Python 3.12 e uma cópia compatível do MDPro4 1.0.9. Passe `--game` para indicar a pasta do cliente e `--output` para indicar um arquivo novo fora da instalação. `--test-only` valida a rotina sem gravar arquivos. O gerador não inclui arquivos do jogo.

Auto Batalha e Correções começam em português do Brasil e salvam a escolha do jogador. Idiomas: português (Brasil), inglês, mandarim simplificado, hindi, espanhol, árabe, francês, bengali, russo, indonésio, urdu e alemão.

[SHA-256 dos arquivos](SHA256SUMS.txt). Projeto independente, sem vínculo com o MDPro4 ou a Konami.
