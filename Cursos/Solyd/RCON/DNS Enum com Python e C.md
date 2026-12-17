---
tags: [curso, rcon, solyd, python, c, dns]
tipo: curso
fonte: "Solyd"
---

# DNS Enum com Python e C

Scripts de força bruta de subdomínios: leem uma wordlist, montam `subdominio.dominio` e tentam resolver o endereço IPv4. Ficam em `Cursos/Solyd/RCON/`.

## Arquivos

| Arquivo | O que faz | Observações |
| --- | --- | --- |
| `dnsenum.py` | Resolve registros `A` de cada subdomínio com `dnspython` | depende do módulo `dnspython` |
| `dnsenum.c` | Resolve IPv4 de cada subdomínio com `gethostbyname` | compilar com `gcc`; usa API legada |
| `dns_wordlist.txt` | Lista de subdomínios usada como entrada | `mail`, `admin`, `advanced`, `painel`, `dashboard`, `mysql` |

## `dnsenum.py`

Instale a dependência (se ainda não estiver disponível) e execute passando o domínio e a wordlist:

```bash
pip install dnspython
python3 dnsenum.py exemplo.com dns_wordlist.txt
```

O script lê `sys.argv[1]` (domínio) e `sys.argv[2]` (wordlist), percorre as linhas e resolve cada `subdominio.dominio` com `resolver.resolve(sub_alvo, "A")`. Respostas encontradas são impressas como `subdominio -> IP`; falhas de resolução são ignoradas.

### Pontos de atenção

- A mensagem de uso diz `python3 dnsbrute.py dominio wordlist.txt`, mas o arquivo é `dnsenum.py`.
- O `except:` genérico também captura `KeyboardInterrupt`; o ideal é tratar `dns.resolver.NXDOMAIN`, `dns.resolver.NoAnswer` e `dns.exception.Timeout` separadamente.
- As consultas são sequenciais; para listas grandes, vale usar concorrência controlada.
- Não há validação de domínio nem verificação de resposta vazia.

## `dnsenum.c`

Compilação e uso:

```bash
gcc dnsenum.c -o dnsenum
./dnsenum exemplo.com dns_wordlist.txt
```

O programa abre a wordlist, lê cada linha com `fgets`, remove o `\n` com `strcspn`, monta `subdominio.dominio` com `sprintf`, chama `gethostbyname` e imprime todos os IPv4 retornados em `h_addr_list` com `inet_ntoa`.

### Pontos de atenção

- `sprintf` escreve em um buffer de 1024 bytes sem verificar o tamanho; `snprintf` evita estouro de buffer.
- `gethostbyname` é uma API legada, não é thread-safe, resolve apenas IPv4 e não permite controlar timeout; o equivalente moderno é `getaddrinfo`.
- O arquivo da wordlist não é fechado com `fclose(file)`.
- A mensagem de uso fala em `./dnsbrute`, mas o binário compilado acima se chama `./dnsenum`.
- O código ignora subdomínios que não resolvem, o que é o comportamento esperado em uma wordlist de força bruta.
- O arquivo termina sem `return 0;` explícito no `main` e sem newline final; em C99 o retorno de `main` é 0 por padrão, mas declarar explicitamente é mais claro.

## Links relacionados

- [[DNS Reverse]]
- [[ZoneTransfer]]
- [[Cursos/Solyd/RCON/_index|Índice de RCON]]
