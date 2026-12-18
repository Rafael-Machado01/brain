---
tags: [curso, rcon, solyd, python, web]
tipo: curso
fonte: "Solyd"
---

# Coleta web com Python

Scripts em Python para percorrer um site, coletar links, encontrar e-mails e testar diretórios com uma wordlist. Ficam em `Cursos/Solyd/RCON/`.

## Arquivos

| Arquivo | O que faz | Observações |
| --- | --- | --- |
| `web_crawler.py` | Percorre as páginas a partir de uma URL e extrai links `<a href>` | imprime `Crawling <url>` e termina com `Done` |
| `email_finder.py` | Igual ao crawler, mas também extrai e-mails do HTML com regex | imprime cada e-mail novo uma única vez |
| `bruteforce_domains.py` | Faz requisição para `<url>/<palavra>` de cada linha da wordlist | imprime URLs cujo status é diferente de `404` |
| `domains-wordlist.txt` | Lista de caminhos usada pelo `bruteforce_domains.py` | `dashboard`, `painel`, `admin`, `wp_login`, `search`, `busca` |

Dependências: `requests` e `beautifulsoup4`.

```bash
pip install requests beautifulsoup4
```

## `web_crawler.py`

```bash
python3 web_crawler.py http://www.bancocn.com
```

O script mantém duas estruturas globais: `TO_CRAWL` (fila de URLs pendentes, usada como pilha com `pop()`) e `CRAWLED` (conjunto de URLs já visitadas). Ele baixa a página com `requests.get`, monta o HTML com `BeautifulSoup`, guarda os links absolutos (`href` começando com `http`) e repete até a fila esvaziar.

### Pontos de atenção

- Só segue links absolutos (`http://`/`https://`); links relativos (`/admin`, `contato.html`) são ignorados.
- Não restringe o domínio: pode sair do site alvo e visitar qualquer URL externa encontrada.
- `requests.get` não tem `timeout`; uma página lenta pode travar o crawler.
- Os `except:` genéricos escondem erros de rede e de parsing; `KeyboardInterrupt` também é capturado dentro de `request`.
- Não limita a profundidade nem o número de páginas: em sites grandes o loop pode demorar muito.
- Use apenas em sites próprios ou com autorização.

## `email_finder.py`

```bash
python3 email_finder.py http://www.bancocn.com
```

Reaproveita a mesma lógica de crawling e adiciona `get_emails`, que aplica a regex `\w[\w\.]+\w@\w[\w\.]+\w` ao HTML de cada página. E-mails repetidos não são impressos de novo porque a lista `EMAILS` é consultada antes.

### Pontos de atenção

- A regex encontra e-mails em texto puro, mas não pega endereços ofuscados (por exemplo, `contato [at] dominio [dot] com`) e pode gerar falsos positivos em scripts ou textos.
- Herda as mesmas limitações do crawler: sem timeout, sem limite de domínio/profundidade e `except:` genéricos.

## `bruteforce_domains.py`

```bash
python3 bruteforce_domains.py http://www.bancocn.com domains-wordlist.txt
```

O script lê a wordlist com `readlines()`, remove os espaços com `strip()`, monta `url_final = "<url>/<palavra>"` e faz `requests.get` em cada endereço. Qualquer resposta com status diferente de `404` é considerada encontrada e impressa:

```text
http://www.bancocn.com/admin -- 200
```

### Pontos de atenção

- Apesar do nome, o script testa caminhos dentro de uma URL, não subdomínios de um domínio.
- Qualquer status diferente de `404` é impresso — inclusive `301`, `302`, `403` e `500`. Vale analisar o código retornado: `403` pode indicar diretório existente com acesso negado, e `301` redirecionamento.
- Não há `timeout` em `requests.get` nem validação de `sys.argv` (faltando argumentos ocorre `IndexError`).
- Se uma requisição lançar exceção, o erro é impresso e o loop continua.
- Não usa threads, então a wordlist é testada sequencialmente.

## Links relacionados

- [[RCON WEB]]
- [[Scanners de rede]]
- [[DNS Enum com Python e C]]
- [[Cursos/Solyd/RCON/_index|Índice de RCON]]
