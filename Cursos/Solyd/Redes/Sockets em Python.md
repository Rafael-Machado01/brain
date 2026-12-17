---
tags: [curso, redes, solyd, python, sockets]
tipo: curso
fonte: "Solyd"
---

# Sockets em Python

## O que é

Um socket é o ponto de comunicação entre dois programas na rede. Em Python, a biblioteca padrão `socket` cria o endpoint com `socket.socket(família, tipo)`:

- `socket.AF_INET` — endereçamento IPv4.
- `socket.SOCK_STREAM` — TCP (orientado a conexão, confiável).
- `socket.SOCK_DGRAM` — UDP (sem conexão).

Os scripts desta aula estão em `Cursos/Solyd/Redes/`.

## Arquivos da aula

| Arquivo | O que faz | Observações |
| --- | --- | --- |
| `server_tcp.py` | Servidor TCP: `bind(("0.0.0.0", 4443))`, `listen(5)`, `accept()`, lê com `recv(1024)` e fecha | Espera uma conexão na porta `4443`; não fica em loop |
| `client_tcp.py` | Cliente TCP: conecta a `google.com:80`, envia um `GET` com `send` e imprime a resposta | Não conversa com o `server_tcp.py` local |
| `client_udp.py` | Cliente UDP: usa `sendto` e `recvfrom` em loop | Está com `SOCK_STREAM`; para UDP deveria ser `SOCK_DGRAM` |
| `client.c` | Rascunho de socket TCP em C | Incompleto: faltam parênteses e `;`; a condição `sock = socket(...) < 0` também tem problema de precedência |
| `transfer.txt` | Texto usado como exemplo de transferência | — |

## Pontos de atenção

- `client_udp.py` cria o socket com `socket.SOCK_STREAM` (TCP), mas chama `sendto` e `recvfrom` (UDP). Com `SOCK_STREAM` sem `connect`, o `sendto` falha e cai no `except`, imprimindo "erro de conexão".
- `client_tcp.py` envia `GET / HTTP/1.1\nHost: www.gooogle.com\n\n\n`. Em HTTP, as linhas precisam terminar com `\r\n`, e o host está com typo (`gooogle`). Além disso, um único `recv` pode não trazer a resposta completa.
- `server_tcp.py` fecha o servidor depois de atender um cliente; para aceitar várias conexões, o `accept` precisaria estar dentro de um laço.
- `client.c` ainda não compila; foi mantido como rascunho.

## Como validar

Para testar o servidor TCP local:

```bash
# terminal 1
cd Cursos/Solyd/Redes
python3 server_tcp.py

# terminal 2
echo "ola" | nc 127.0.0.1 4443
```

## Links relacionados

- [[Cursos/Solyd/Redes/_index|Índice de Redes]]
- [[Cursos/Solyd/Redes/Introdução|Introdução a Redes]]
- [[NetCat]]
