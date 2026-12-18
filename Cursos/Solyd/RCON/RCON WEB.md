---
tags: [curso, rcon, solyd, web]
tipo: curso
fonte: "Solyd"
---

# RCON WEB

Reconhecimento de aplicações web: mapear páginas, links, arquivos expostos e diretórios.

## O que procurar

- Todos os links referenciados pelo site (web crawling).
- Imagens e onde estão armazenadas.
- `robots.txt` e `sitemap.xml`, que podem listar caminhos que os administradores não querem indexar.
- Diretórios e arquivos comuns (painéis, áreas administrativas, scripts etc.).

Para buscas indexadas no Google, use [[Google Hacking]], por exemplo:

```text
site:bancocn.com
```

## Burp Suite

O Burp Suite intercepta e mapeia o tráfego entre o navegador e o servidor. A aba **Target → Site map** mostra hosts, caminhos, métodos, códigos de status, tamanhos e tipos MIME encontrados ao navegar pelo site.

![[Pasted image 20261218062121.png]]

No exemplo, o site map de `www.bancocn.com` mostra a página inicial (`/`) e os scripts em `/assets/`.

## Dirb

O `dirb` é um scanner de conteúdo web que faz força bruta de diretórios e arquivos usando uma wordlist.

```bash
dirb http://www.bancocn.com -v
```

Também é possível começar a partir de um caminho já conhecido:

```bash
dirb http://www.bancocn.com/admin -v
```

- `-v` exibe as URLs encontradas.
- Use somente em alvos autorizados (`bancocn.com` é o laboratório do curso).

## Scripts da aula

Os scripts em `Cursos/Solyd/RCON/` fazem coleta parecida em Python: [[Coleta web com Python]].

## Links relacionados

- [[Coleta web com Python]]
- [[Google Hacking]]
- [[Nmap]]
- [[Cursos/Solyd/RCON/_index|Índice de RCON]]
