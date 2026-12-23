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

Primeiro padrão de segurança. Usa RC4 com IVs de 24 bits e uma chave compartilhada fixa. Tem falhas graves e está obsoleto.

#### Autenticação

![[Pasted image 20261223081545.png]]

No modo Shared Key, o AP envia um desafio em texto claro; o dispositivo cifra o desafio com a chave configurada e devolve. O AP decifra com a mesma chave e compara. Como o desafio é cifrado com a própria chave que se quer provar, quem captura os dois lados consegue testar chaves offline.

#### Criptografia

![[Pasted image 20261223081759.png]]

O IV de 24 bits é concatenado com a chave compartilhada para gerar a chave por pacote do RC4. O payload recebe um CRC-32 (ICV) e é cifrado com o keystream.

Dois problemas: IVs repetidos geram o mesmo keystream (e o IV vai em claro no pacote); e o CRC é linear, o que permite alterar a mensagem sem invalidar o CRC. Na prática, capturando IVs suficientes é possível recuperar a chave (FMS/PTW) — ver [[Invadindo Rede WEP - FMS]].

#### Ataques

![[Pasted image 20261223082237.png]]

- **FMS:** explora IVs fracos e o RC4 para deduzir a chave.
- **IVs fracos:** captura pacotes com IVs específicos que facilitam a análise.
- **Reutilização de IV:** com 24 bits, os IVs se repetem em redes com tráfego alto; o keystream repetido pode ser analisado.
- **Injeção e replay:** injetar pacotes forjados ou reenviar capturas para gerar mais tráfego (ex.: ARP replay).
- **Força bruta e dicionário:** testar chaves candidatas, quando o espaço de chaves é pequeno.

### WPA/WPA2 (Wi-Fi Protected Access)

Substituiu o WEP. O WPA2 usa AES (CCMP), integridade para detectar pacotes adulterados e chaves dinâmicas por sessão. O CCMP usa um contador de pacote (PN) para nunca repetir o keystream; a chave de sessão em si é a mesma durante a conexão. No modo Enterprise, a autenticação usa 802.1X/EAP com um servidor RADIUS.

![[Pasted image 20261223082730.png]]

#### Derivação das chaves

No modo PSK, a PMK (Pairwise Master Key) é derivada da senha e do SSID:

`PMK = PBKDF2(PSK, SSID, 4096, 256)`

No handshake de quatro vias, AP e cliente trocam nonces e derivam a PTK (Pairwise Transient Key):

`PTK = PRF(PMK, ANonce, SNonce, MAC do AP, MAC do cliente)` (simplificado)

Como os nonces mudam a cada conexão, cada sessão gera uma PTK diferente. No WPA2 com AES (CCMP), a PTK se divide em:

- **KCK:** calcula o MIC (integridade das mensagens do handshake).
- **KEK:** cifra a GTK na mensagem 3.
- **TK:** cifra os dados unicast da sessão.

A **GTK** (Group Temporal Key) cifra o tráfego broadcast/multicast e é distribuída pelo AP na mensagem 3.

#### Modo Enterprise

No WPA/WPA2-Enterprise, cada cliente se autentica com credenciais próprias via 802.1X/EAP. O AP repassa as mensagens EAP para o servidor RADIUS, que valida o cliente e entrega a PMK ao AP; em seguida acontece o 4-way handshake.

![[Pasted image 20261223083213.png]]

#### Pontos fracos

- **Dicionário offline:** quem captura as mensagens 1 e 2 do handshake tem os nonces, os MACs e o MIC. Pode testar senhas no próprio computador até o MIC bater. Por isso uma senha longa e aleatória importa tanto.
- **PMKID:** ataque divulgado em 2018 pela equipe do Hashcat que testa senhas offline sem capturar o handshake completo e sem nenhum cliente conectado.
- **WPS:** o PIN de 8 dígitos pode ser atacado por força bruta (ver abaixo).

#### O que é o PMKID

É um identificador da PMK, usado para cache em roaming (o cliente volta a um AP sem refazer toda a autenticação):

`PMKID = HMAC-SHA1-128(PMK, "PMK Name" || MAC do AP || MAC do cliente)`

#### Onde está o problema

Muitos roteadores incluem o PMKID já na **mensagem 1** do handshake, no campo RSN. Então o atacante:

1. Tenta se associar ao AP, sem saber a senha.
2. Recebe a mensagem 1 com o PMKID.
3. No próprio computador, para cada senha candidata, calcula a PMK e depois o PMKID, e compara.

### WPS (Wi-Fi Protected Setup)

Facilita a configuração por PIN ou botão. O PIN tem 8 dígitos: os 7 primeiros são escolhidos (ou definidos pelo fabricante) e o último é um dígito verificador (checksum). A entropia útil é de 7 dígitos e o PIN é validado em duas partes.

![[Pasted image 20261223083653.png]]

#### Como o WPS com PIN funciona

O PIN é verificado em duas partes: a primeira com 4 dígitos (10.000 combinações) e a segunda com 3 dígitos (1.000 combinações) mais o checksum. Durante a troca, o roteador se compromete com cada parte enviando dois hashes:

- `E-Hash1 = HMAC(AuthKey, E-S1 || PSK1 || PKE || PKR)`
- `E-Hash2 = HMAC(AuthKey, E-S2 || PSK2 || PKE || PKR)`

Quem conversa com o roteador já conhece os hashes e as chaves públicas, e obtém a AuthKey porque participa da troca Diffie-Hellman. Só faltam E-S1, E-S2 e o PIN.

Em alguns chips, E-S1 e E-S2 são **previsíveis**: ficam zerados, ou saem de um gerador pseudoaleatório fraco, cujo estado dá para deduzir a partir de outros valores enviados. Com eles, basta testar no máximo 10.000 opções para a primeira parte e 1.000 para a segunda (3 dígitos + checksum), o que costuma levar segundos. Esse é o ataque **Pixie Dust**.

### WPA3 (Wi-Fi Protected Access 3)

Usa SAE (Simultaneous Authentication of Equals) no lugar do PSK. Cada dispositivo negocia uma chave individual, há forward secrecy (comprometer a senha no futuro não revela sessões passadas), proteção contra ataques de dicionário offline e criptografia para redes abertas (OWE).

![[Pasted image 20261223084307.png]]

#### Fluxo

1. **SAE Commit:** cliente e AP trocam valores efêmeros.
2. **SAE Confirm:** cada lado prova que chegou à mesma chave; surge a PMK.
3. **Associação:** cliente e AP trocam capacidades e se associam.
4. **4-way handshake:** mesma estrutura do WPA2, mas usando a PMK gerada pelo SAE, derivando PTK, GTK e IGTK.

O principal ataque é o **downgrade** para WPA2 quando a rede está em modo de transição. Também existem ataques de canal lateral e configurações fracas, mas o SAE em si não permite testar senhas offline a partir do handshake.

## Links relacionados

- [[Cursos/Solyd/Wireless/_index|Wireless — índice]]
- [[Mac]]
- [[Ethernet Frame]]
- [[Manipulando interface Wireless]]
- [[Descobrir redes ocultas]]
- [[Dauth|Deauth e filtro de MAC]]
- [[Descobrindo SSID com BruteForce|Descobrindo o SSID com brute force]]
- [[Invadindo Rede WEP - FMS|Invadindo uma rede WEP — FMS]]
- [[Wifite]]
- [[Cursos/Solyd/Redes/Introdução|Introdução a Redes]]
