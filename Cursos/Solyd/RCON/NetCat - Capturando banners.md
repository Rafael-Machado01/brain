---
tags: [curso, rcon, solyd, netcat]
tipo: curso
fonte: "Solyd"
---

# NetCat — Capturando banners

Capturando o banner HTTP de `assiscity.com` na porta 80:

```bash
nc assiscity.com 80
```

Resposta do servidor:

```text
HTTP/1.1 400 Bad Request
Server: cloudflare
Date: Thu, 17 Dec 2026 21:47:08 GMT
Content-Type: text/html
Content-Length: 155
Connection: close
CF-RAY: -

<html>
<head><title>400 Bad Request</title></head>
<body>
<center><h1>400 Bad Request</h1></center>
<hr><center>cloudflare</center>
</body>
</html>
```

## Procurando portas abertas

```bash
nc -zv 127.0.0.1 1-255
```

```text
localhost [127.0.0.1] 22 (ssh) open
```

## Links relacionados

- [[NetCat]]
- [[Nmap]]
- [[Cursos/Solyd/RCON/_index|Índice de RCON]]
