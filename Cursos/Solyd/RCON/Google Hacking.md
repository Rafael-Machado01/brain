---
tags: [curso, rcon, solyd, osint, google-hacking]
tipo: curso
fonte: "Solyd"
---

# Google Hacking (Google Dorking)

## Operadores básicos

| Operador | O que faz | Exemplo |
| --- | --- | --- |
| `site:` | Restringe a busca a um domínio | `site:meusite.com.br` |
| `filetype:` | Busca por extensão de arquivo | `filetype:pdf relatório` |
| `intitle:` | Busca termo no `<title>` da página | `intitle:"index of"` |
| `inurl:` | Busca termo na URL | `inurl:admin` |
| `intext:` | Busca termo no corpo da página | `intext:"senha"` |
| `-palavra` | Exclui resultados com essa palavra | `corrida -formula -1` |
| `"frase exata"` | Busca frase exata | `"erro interno do servidor"` |
| `OR` / `\|` | Qualquer um dos termos | `login OR acesso` |
| `*` | Coringa dentro de uma frase | `"senha * padrão"` |

## Combinações comuns em recon (uso autorizado)

```text
site:seudominio.com filetype:sql
```

Procura dumps de banco expostos no seu próprio domínio.

```text
site:seudominio.com inurl:"?id="
```

Mapeia rotas com parâmetros via GET — útil para depois testar manualmente (ou com ferramentas como Burp Suite / sqlmap) se há sanitização adequada.

```text
intitle:"index of" site:seudominio.com
```

Acha diretórios com listagem aberta (sem `index.html` bloqueando).

```text
filetype:env "DB_PASSWORD"
```

Clássico para achar arquivos `.env` vazados — só rode contra seu próprio domínio ou alvo autorizado.

## Exemplos de dorks

Excluir palavras:

```text
corrida -formula -1
```

Apenas dentro do domínio:

```text
site:caveiratech.com crypter -trojan
```

Busca no site `caveiratech.com` a palavra `crypter`, excluindo resultados com a palavra `trojan`.

Achar parâmetros:

```text
inurl:".php?id="
```

Rota que recebe o parâmetro `id` via GET — por exemplo, uma possível porta para SQL injection caso não haja sanitização.

Tipo de arquivos:

```text
filetype:sql backup
```

Acha dumps de banco de dados.

```text
filetype:zip backup site:gov.br
```

No título:

```text
intitle:"index of"
```

## robots.txt — o que costuma aparecer

`robots.txt` não é uma barreira de segurança (é só uma convenção que bots "educados" seguem), mas revela:

- Caminhos que o dono do site não quer indexados (`Disallow: /admin/`, `/backup/`, `/.git/`) — ou seja, uma pista do que existe, não uma proteção.
- `Sitemap:` apontando para o mapa do site.
- Diferenças entre `User-agent: *` e regras para bots específicos.

Em testes autorizados, `robots.txt` é sempre o primeiro arquivo a olhar, junto com `/.well-known/security.txt` (se existir, traz o contato oficial para reportar vulnerabilidades).

## GHDB — Google Hacking Data Base

Dorks prontas para cada tipo de stack:

- [Exploit-DB — Google Hacking Database](https://www.exploit-db.com/google-hacking-database)

## Links relacionados

- [[Cursos/Solyd/RCON/_index|Índice de RCON]]
