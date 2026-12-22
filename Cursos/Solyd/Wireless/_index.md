---
tags: [index, cursos, wireless, solyd]
tipo: index
---

# Wireless — Solyd

Mapa das notas de auditoria wireless do curso: fundamentos de 802.11 e Ethernet, modo monitor, captura, redes ocultas e automação com `Wifite`. As imagens ficam em `Anexos/`; o laboratório local não é versionado.

| Nota | Assunto |
| --- | --- |
| [[Cursos/Solyd/Wireless/Introdução\|Introdução ao Wireless]] | padrões 802.11, frequências, canais, antenas, tipos de rede e criptografia |
| [[Mac]] | estrutura do endereço MAC, OUI e bits de controle |
| [[Ethernet Frame]] | campos do quadro Ethernet e funcionamento do ARP |
| [[Manipulando interface Wireless]] | modo monitor, `airmon-ng` e `airodump-ng` |
| [[Descobrir redes ocultas]] | ESSID oculto, deauth e filtro de MAC |
| [[Wifite]] | auditoria automatizada e quebra de WEP no laboratório |
| [[Cursos/Solyd/Wireless/Laboratório\|Laboratório Solyd WiFi]] | containers, imagens e logs do laboratório |

## Scripts

- `Cursos/Solyd/solydlab.sh` — sobe, para e limpa o laboratório (`start`, `stop`, `clean`).

## Observações

- As redes e os BSSIDs das capturas são simulados pelo laboratório do curso; endereços começando com `02:` são localmente administrados.
- A chave WEP obtida em [[Wifite]] foi omitida. Quebre a rede do seu próprio laboratório para obter a sua.
- Deauth, captura e força bruta são para estudo em redes próprias ou com autorização escrita.

## Links relacionados

- [[Cursos/Solyd/_index|Solyd]]
- [[Cursos/Solyd/Redes/_index|Redes]]
