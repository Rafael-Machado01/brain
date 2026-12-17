---
tags: [curso, rcon, solyd, python, c, sockets]
tipo: curso
fonte: "Solyd"
---

# Scanners de rede

Scripts em Python e C que usam sockets e ICMP para descobrir portas abertas e hosts ativos. Ficam em `Cursos/Solyd/RCON/`.

## Arquivos

| Arquivo | O que faz | Observações |
| --- | --- | --- |
| `port_scan.py` | TCP connect scan nas portas populares | pede o host com `input`, timeout de 0,5 s e usa `connect_ex` |
| `port_scan.c` | TCP connect scan nas portas 1–5000 | sem timeout e sequencial; compilar com `gcc` |
| `icmp_fast_scan.py` | Envia ICMP echo requests para uma faixa `/24` e coleta respostas | exige socket bruto (root) e grava os hosts encontrados em `log1.txt` |
| `log1.txt` | Saída gerada pelo `icmp_fast_scan.py` | no momento contém `[]` |

## `port_scan.py`

Pergunta o host, percorre uma lista fixa de portas populares (`21`, `22`, `23`, `25`, `80`, `443`, `445`, `8000`, `8080`, `8443`, `3306`, `139`, `135`) e imprime `open` ou `closed` conforme o retorno de `connect_ex`.

```bash
python3 port_scan.py
```

### Pontos de atenção

- `connect_ex` retorna `0` quando a conexão funciona; qualquer outro valor pode significar porta fechada, filtrada por firewall ou timeout, não só `closed`.
- O socket criado a cada porta não é fechado explicitamente (`client.close()`); o ideal é usar `with socket.socket(...) as client:` ou fechar ao final de cada iteração.
- `import sys` não é usado.
- A lista de portas é fixa; o script não varre todas as portas e nem aceita uma faixa por parâmetro.
- Use apenas em hosts seus ou em ambientes autorizados.

## `port_scan.c`

Compilação e uso:

```bash
gcc port_scan.c -o port_scan
./port_scan 127.0.0.1
```

O programa preenche `sockaddr_in` com `inet_addr(host)`, percorre as portas de 1 a 5000 e imprime as que aceitam conexão.

### Pontos de atenção

- O `connect` é bloqueante e não tem timeout; em hosts que descartam pacotes o scan pode demorar muito.
- `socket()` é chamado para cada porta; se retornar `-1`, o código só imprime o erro e continua chamando `connect()` com um descritor inválido.
- `inet_addr` aceita apenas IPv4 e retorna `INADDR_NONE` para endereços inválidos; não há validação do argumento.
- A mensagem de uso fala em `./portscanner`, mas o comando acima gera `./port_scan`; também falta `\n` no final da mensagem.
- A struct `server_addr` não é zerada com `memset` (o campo `sin_zero` fica com lixo), embora os campos usados sejam preenchidos.
- O scan é sequencial; com 5000 portas em um host sem resposta, cada `connect` pode esperar o timeout do sistema.

## `icmp_fast_scan.py`

Faz um ping sweep na faixa definida em `ips` (`153.152.10.0/24`, atualmente um range público — troque para uma rede local ou autorizada) e salva os IPs que responderem em `log1.txt`:

```bash
sudo python3 icmp_fast_scan.py
```

O script monta o pacote ICMP manualmente (`struct.pack` e `checksum`), envia com socket `SOCK_RAW`/`IPPROTO_ICMP` e usa uma thread para escutar as respostas. Ao final, grava a lista de IPs encontrados no formato de lista Python (`[]` quando ninguém responde).

### Pontos de atenção

- Sockets brutos exigem `root`; sem permissão o `PermissionError` é ignorado silenciosamente e o script termina sem enviar nada.
- A faixa `153.152.10.0/24` é pública e está fixa no código; use somente em redes próprias ou com autorização explícita.
- O parâmetro `timeout=1` de `ping` não controla tempo de espera: ele é usado apenas para derivar o `packet_id` via `id(timeout)`; o `listen` usa um `time.sleep(2)` fixo.
- `checksum` usa `/` (divisão em float) em vez de `//` em `count_to`; funciona, mas a divisão inteira deixa a intenção mais clara.
- A lista `responses` é compartilhada entre as threads sem lock.
- As threads não são unidas com `join()`; o processo só termina quando as threads não-daemon finalizam.
- O arquivo aberto em `rotate` não é fechado explicitamente com `close()`/`with`.
- Altere `ips` e `file_name` no bloco `if __name__ == "__main__":` para reaproveitar o script.

## Links relacionados

- [[Cursos/Solyd/RCON/_index|Índice de RCON]]
- [[Nmap]]
- [[NetCat - Capturando banners]]
- [[Cursos/Solyd/Redes/Sockets em Python|Sockets em Python]]
