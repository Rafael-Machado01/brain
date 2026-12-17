---
tags: [curso, redes, solyd, socat]
tipo: curso
fonte: "Solyd"
---

# SOCAT

## Abrindo a porta

```bash
socat -dd tcp4-listen:3000 -
```

## Se conectando

Em outro terminal:

```bash
socat -dd tcp:127.0.0.1:3000 -
```

## Conexão TTY

```bash
socat file:`tty`,raw,echo=0 tcp-listen:4447
```

```bash
socat exec:"bash -li",pty,stderr,setsid,sigint,sane tcp:127.0.0.1:4447
```

## Links relacionados

- [[Cursos/Solyd/Redes/_index|Índice de Redes]]
- [[NetCat]]
- [[NGROK]]
