---
tags: [curso, wireless, solyd, wifi, redes]
tipo: curso
fonte: "Solyd"
---

# Introdução ao Wireless

Fundamentos de redes sem fio: padrões IEEE 802.11, frequências, canais, antenas, tipos de rede e evolução da criptografia.

![[Pasted image 20261220183437.png]]

## Padrões IEEE 802.11

A família 802.11 define a comunicação Wi-Fi. Cada geração muda a faixa de frequência, a taxa e a técnica de transmissão:

| Padrão | Ano | Frequência | Taxa | Técnica |
| --- | --- | --- | --- | --- |
| 802.11 | 1997 | 2,4 GHz | 2 Mbps | — |
| 802.11a | 1999 | 5 GHz | 54 Mbps | OFDM |
| 802.11b | 1999 | 2,4 GHz | 11 Mbps | DSSS |
| 802.11g | 2003 | 2,4 GHz | 54 Mbps | OFDM e DSSS |
| 802.11n | 2009 | 2,4/5 GHz | 600 Mbps | SU-MIMO |
| 802.11ac | 2014 | 5 GHz | 3,6 Gbps | MU-MIMO (down) |
| 802.11ax | 2019 | 2,4/5 GHz | 10 Gbps | MU-MIMO (down/up) |

## Frequência e cobertura

Quanto maior a frequência, menor a cobertura e maior a dificuldade de atravessar obstáculos. Por isso, 2,4 GHz alcança mais longe e 5 GHz oferece mais velocidade e menos interferência em distâncias curtas.

## Canais e interferência

![[Pasted image 20261220183758.png]]

Na faixa de 2,4 GHz, os canais têm 20 MHz de largura e se sobrepõem. No Brasil, a faixa vai até o canal 13; a combinação 1, 6 e 11 é a mais usada porque os três não se sobrepõem. A faixa de 5 GHz tem mais canais e menos sobreposição.

## Tipos de antenas

![[Pasted image 20261220183947.png]]

- **Omnidirecional:** irradia em todas as direções; cobre uma área ampla, com alcance menor.
- **Unidirecional:** concentra o sinal em uma direção; serve para foco e longa distância.

## Access Point

- **BSSID:** identificador do rádio/AP, normalmente o MAC do dispositivo.
- **ESSID:** nome da rede (o que aparece no scan).

### IBSS (ad-hoc)

Rede sem AP: os dispositivos se comunicam diretamente. Útil para conexões temporárias.

### BSS (Basic Service Set)

Rede básica com um único AP, oferecendo conectividade entre os dispositivos. É o modelo de uma rede doméstica.

### ESS (Extended Service Set)

Vários APs compartilham o mesmo ESSID, permitindo roaming. É o modelo usado em organizações.

## Criptografia

### OPEN

Rede aberta, sem criptografia. Qualquer dispositivo pode se associar e o tráfego pode ser capturado.

### WEP (Wired Equivalent Privacy)

Primeiro padrão de segurança. Usa RC4 com IVs de 24 bits e tem falhas graves: o IV é reutilizado e pode ser recuperado com a captura de tráfego (ver [[Wifite]]).

### WPA/WPA2 (Wi-Fi Protected Access)

Substituiu o WEP. O WPA2 usa AES (CCMP) e deriva a chave do PSK no handshake de quatro vias. Ataques comuns capturam o handshake e tentam um dicionário offline.

### WPS (Wi-Fi Protected Setup)

Facilita a configuração por PIN ou botão. O PIN de 8 dígitos tem pouca entropia e pode ser atacado por força bruta (Pixie Dust e ataques online).

### WPA3 (Wi-Fi Protected Access 3)

Usa SAE (Simultaneous Authentication of Equals) no lugar do PSK, protege contra ataques de dicionário offline e adiciona criptografia para redes abertas (OWE). Ainda assim, configurações fracas e modos de transição podem ser explorados.

## Links relacionados

- [[Cursos/Solyd/Wireless/_index|Wireless — índice]]
- [[Mac]]
- [[Ethernet Frame]]
- [[Manipulando interface Wireless]]
- [[Descobrir redes ocultas]]
- [[Wifite]]
- [[Cursos/Solyd/Redes/Introdução|Introdução a Redes]]
