---
tags: [curso, wireless, solyd, redes, ethernet, arp]
tipo: curso
fonte: "Solyd"
---

# Ethernet Frame e ARP

O quadro Ethernet é a base da comunicação na camada de enlace: ele encapsula os pacotes da camada de rede e carrega os endereços MAC de origem e destino.

![[Pasted image 20261220202030.png]]

## Campos do quadro

| Campo | Tamanho | Função |
| --- | --- | --- |
| Preâmbulo | 8 bytes | Sincroniza o receptor (7 bytes de `10101010` + 1 byte SFD). |
| Destino | 6 bytes | MAC de destino. |
| Origem | 6 bytes | MAC de origem. |
| Tipo/Tamanho | 2 bytes | EtherType (protocolo da camada superior, ex.: `0x0800` = IPv4, `0x0806` = ARP) ou tamanho do payload. |
| Dados | 46–1500 bytes | Payload; se for menor que 46, é preenchido com padding. |
| FCS | 4 bytes | CRC-32 para detectar erros. |

O preâmbulo e o SFD são gerados pela camada física; o quadro Ethernet começa no endereço de destino.

## ARP

O ARP (Address Resolution Protocol) mapeia um IPv4 para um MAC dentro da LAN. O host que quer falar com `192.168.1.23` pergunta em broadcast "quem tem esse IP?"; o dono responde em unicast com o seu MAC.

![[Pasted image 20261220202313.png]]

O cabeçalho ARP tem:

- tipo de hardware (Ethernet = 1);
- tipo de protocolo (IPv4 = `0x0800`);
- tamanho do endereço de hardware (6) e do protocolo (4);
- operação (`1` = request, `2` = reply);
- MAC e IP de origem;
- MAC e IP de destino.

![[Pasted image 20261220202401.png]]

### ARP spoofing

Como o ARP não tem autenticação, qualquer host pode enviar respostas falsas dizendo que o gateway está em outro MAC. A vítima atualiza a tabela ARP e passa a enviar o tráfego para o atacante, que pode interceptar, alterar ou redirecionar os pacotes (MITM). A defesa passa por tabelas ARP estáticas, monitoramento e segmentação de rede.

## Links relacionados

- [[Cursos/Solyd/Wireless/_index|Wireless — índice]]
- [[Mac]]
- [[Cursos/Solyd/Redes/Introdução|Introdução a Redes]]
