---
tags: [curso, wireless, solyd, redes, mac]
tipo: curso
fonte: "Solyd"
---

# Endereçamento MAC

O MAC (Media Access Control) é um identificador de 48 bits atribuído à interface de rede. Na prática, é escrito como seis octetos em hexadecimal (`aa:bb:cc:dd:ee:ff`).

![[Pasted image 20261220201546.png]]

## Estrutura

- **OUI (Organizationally Unique Identifier):** os três primeiros octetos identificam o fabricante. São atribuídos pelo IEEE.
- **NIC (Network Interface Controller):** os três últimos octetos identificam a interface dentro do fabricante.

O primeiro octeto também carrega dois bits de controle:

- **I/G (Individual/Group):** o bit menos significativo (b0). `0` = unicast (um destinatário); `1` = multicast (grupo).
- **U/L (Universal/Local):** o segundo bit menos significativo (b1). `0` = endereço global, atribuído pelo fabricante (OUI); `1` = endereço local, administrado por software.

Um MAC começando com `02:` tem o bit U/L em `1` e o I/G em `0`: é um endereço localmente administrado e unicast. É o padrão de interfaces virtuais e de laboratórios.

## Filtro de MAC

O MAC pode ser alterado por software com `macchanger` (ver [[Dauth|Deauth e filtro de MAC]]). Isso derruba o filtro de MAC de redes que só permitem dispositivos cadastrados, mas não é uma proteção real: o endereço é facilmente falsificado.

## Links relacionados

- [[Cursos/Solyd/Wireless/_index|Wireless — índice]]
- [[Ethernet Frame]]
- [[Dauth|Deauth e filtro de MAC]]
- [[Cursos/Solyd/Redes/Introdução|Introdução a Redes]]
