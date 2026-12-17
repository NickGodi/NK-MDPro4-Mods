# Mods NK para MDPro4

Pacotes dos mods NK para MDPro4 1.0.9 no Windows. As versoes conferidas abaixo correspondem aos arquivos da instalacao em uso.

- [NK Auto Batalha 0.2.10](NK-Auto-Batalha-0.2.10.zip): automacao opcional de batalha local contra IA, no motor YGOPro.
- [NK Correcoes 0.2.4](NK-Correcoes-0.2.4.zip): sucessor do NK Duplo Clique, com atalhos e ajustes de prompts no YGOPro. Encerra o primeiro turno em duelo local quando a unica acao legal restante e encerrar, inclusive apos invocar. A DLL ainda se chama NK.DuploClique.dll.
- [Zona Central v2](Zona-Central-v2.py): gerador Python 3.12 para a colocacao automatica no YGOPro. A prioridade e 4, 2, 1, 3, 5 nas fileiras principais e esquerda antes da direita nas zonas adicionais.

## Uso

Para os ZIPs, com o jogo fechado e o BepInEx IL2CPP ja instalado, extraia a pasta BepInEx na raiz do jogo e reabra. Nao use os mods em duelos online.

O gerador Zona Central requer uma copia local compativel do cliente 1.0.9; ele nao baixa nem inclui DLL do jogo. Passe --game para indicar a pasta do cliente e --output para indicar um arquivo novo fora da instalacao. Use --test-only para validar a rotina sem gravar nada. O candidato experimental do motor nativo Master Duel nao esta incluido.

Projeto independente, sem vínculo com o MDPro4 ou a Konami. Esta página reúne apenas os mods NK.
