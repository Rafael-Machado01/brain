---
tags: [curso, redes, solyd, protocolos]
tipo: curso
fonte: "Solyd"
---

# Introdução a Redes

## LAN

Local Area Network — rede local.

## WAN

Wide Area Network — rede de longa distância.

## Modelo de camadas — Kurose

![[Pasted image 20261216214011.png]]

## IP — Internet Protocol

Conjunto de regras. Endereço lógico de cada dispositivo, facilitando a comunicação.

![[Pasted image 20261216214209.png]]

IPv4:

- Public IP
- Private IP
- 32 bits

IPv6:

- 128 bits

## DHCP — Dynamic Host Configuration Protocol

Ele decide qual será o seu IP. Em uma LAN, o padrão é `192.168.1.x`, com `x` de 2 a 255.

![[Pasted image 20261216214622.png]]

## NAT — Network Address Translation

![[Pasted image 20261216215012.png]]

O client manda a fonte e o destino. O NAT altera a fonte (IP/porta).

Por quê? Na WAN, os dispositivos da LAN têm o mesmo IP público; o NAT sabe quem pediu cada conexão.

## ARP — Address Resolution Protocol

![[Pasted image 20261216215245.png]]

Cada dispositivo de rede tem o endereço MAC. O ARP é quem identifica os endereços MAC.

## UDP — User Datagram Protocol

Ele envia e não precisa de conexão; ele apenas envia.

- Cabeçalho de 8 bytes
- Sem recuperação de erros
- Não reenvia pacotes perdidos
- Sem controle

## TCP — Transmission Control Protocol

Ele exige uma resposta de como foi recebido o pacote.

- Cabeçalho de 20 bytes (mínimo)
- Reenvia pacotes até ser aceito
- Mantém pacotes em ordem
- Three-way handshake: confirma antes de enviar o pacote, criando a conexão

## DNS — Domain Name System

Livro de endereços: pesquisa o IP pelo nome.

`google.com` -> `10.10.10.10` (exemplo)

![[Pasted image 20261216220030.png|558]]

## Aplicações — Portas

![[Pasted image 20261216220339.png]]

## Links relacionados

- [[Cursos/Solyd/Redes/_index|Índice de Redes]]
- [[NetCat]]
- [[NCat]]
- [[NGROK]]
- [[SOCAT]]
- [[Sockets em Python]]
