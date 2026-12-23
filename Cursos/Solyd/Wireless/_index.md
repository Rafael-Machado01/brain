---
tags: [index, cursos, wireless, solyd]
tipo: index
---

# Wireless — Solyd

Mapa das notas de auditoria wireless do curso: fundamentos de 802.11 e Ethernet, modo monitor, captura, redes ocultas, ataques e automação com `Wifite`. As imagens ficam em `Anexos/`; o laboratório e as capturas locais não são versionados.

| Nota | Assunto |
| --- | --- |
| [[Cursos/Solyd/Wireless/Introdução\|Introdução ao Wireless]] | padrões 802.11, frequências, canais, antenas, tipos de rede e criptografia |
| [[Mac]] | estrutura do endereço MAC, OUI e bits de controle |
| [[Ethernet Frame]] | campos do quadro Ethernet e funcionamento do ARP |
| [[Manipulando interface Wireless]] | modo monitor, `airmon-ng` e `airodump-ng` |
| [[Descobrir redes ocultas]] | ESSID oculto e captura de probe/associação |
| [[Wifite]] | auditoria automatizada e quebra de WEP no laboratório |
| [[Cursos/Solyd/Wireless/Laboratório\|Laboratório Solyd WiFi]] | containers, imagens e logs do laboratório |

## Ataques

| Nota | Assunto |
| --- | --- |
| [[Cursos/Solyd/Wireless/Atacks/Dauth\|Deauth e filtro de MAC]] | desautenticação em broadcast ou direcionada e troca de MAC |
| [[Cursos/Solyd/Wireless/Atacks/Descobrindo SSID com BruteForce\|Descobrindo o SSID com brute force]] | `cracken`, smartlist, `mdk4` e conexão à rede aberta |
| [[Cursos/Solyd/Wireless/Atacks/Invadindo Rede WEP - FMS\|Invadindo uma rede WEP — FMS]] | fake auth, ARP replay, captura de IVs e `aircrack-ng` |

## Arquivos locais

- `Atacks/bruteforce/` — wordlists pequenas (`wifi-list.txt`, `smart-list.txt`, `wifi-9.txt`) e `free-wifi.conf`, versionadas por serem dados fictícios de laboratório.
- `Atacks/wep/` — `wep-01.cap` (~120 MB), CSVs/netxml, `wep.conf` com a chave e `replay_arp-*.cap` ficam apenas no disco local do Kali e são ignorados pelo Git.

## Scripts

- `Cursos/Solyd/solydlab.sh` — sobe, para e limpa o laboratório (`start`, `stop`, `clean`).

## Observações

- As redes e os BSSIDs das capturas são simulados pelo laboratório do curso; endereços começando com `02:` são localmente administrados.
- A chave WEP obtida em [[Wifite]] e na [[Cursos/Solyd/Wireless/Atacks/Invadindo Rede WEP - FMS|nota de FMS]] foi omitida. Quebre a rede do seu próprio laboratório para obter a sua.
- Deauth, captura e força bruta são para estudo em redes próprias ou com autorização escrita.

## Links relacionados

- [[Cursos/Solyd/_index|Solyd]]
- [[Cursos/Solyd/Redes/_index|Redes]]
