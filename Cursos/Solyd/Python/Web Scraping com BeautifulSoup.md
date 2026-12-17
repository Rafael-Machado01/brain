---
tags: [curso, python, solyd, scraping, beautifulsoup]
tipo: curso
fonte: "Solyd"
---

# Web Scraping com BeautifulSoup

## O que é

Web scraping é extrair dados de páginas HTML. O projeto `04-Caller/main.py` usa `requests` para baixar o HTML, `BeautifulSoup` para navegar na árvore e `re` (expressões regulares) para encontrar telefones no texto.

## Fluxo do script

1. `requisicao(url)` baixa a página e devolve o HTML quando o status é `200`.
2. `parsing(response)` cria `BeautifulSoup(response, "html.parser")`.
3. `encontrarLinks(soup)` procura os cards e coleta o atributo `href` de cada `<a>`.
4. `encontrarTelefones(soup)` pega a descrição e aplica uma regex de telefone brasileiro.
5. `descobrirTelefones()` percorre os links, visita cada anúncio e salva os telefones em `telefones.csv` no modo append.
6. Em `__main__`, duas `Thread` executam `descobrirTelefones` ao mesmo tempo.

## Exemplos de extração

```python
from bs4 import BeautifulSoup

soup = BeautifulSoup(html, "html.parser")
cards_pai = soup.find("div", class_="ui three doubling link cards")
cards = cards_pai.find_all("a")
links = [card["href"] for card in cards]
```

Regex usada:

```python
import re

padrao = r"\(?0?([1-9]{2})[ \.\)]{0,2}(9\d{4})[ \-\.]?(\d{4})"
telefones = re.findall(padrao, descricao)
# cada item é uma tupla: (DDD, primeira parte do celular, última parte)
```

`re.findall` devolve uma lista de tuplas com os grupos de captura; depois `salvar` junta os três grupos e grava uma linha no CSV.

## Pontos de atenção

- Trate `cards_pai is None` e resultados vazios: se a estrutura HTML mudar, chamar `.find_all` em `None` gera `AttributeError`.
- O script usa `except:` vazio em vários pontos; prefira exceções específicas e registre o erro. Veja [[Tratamento de Exceções em Python]].
- As duas threads compartilham `LINKS` e `TELEFONES` e escrevem no mesmo arquivo. Isso pode gerar condições de corrida ou linhas intercaladas; para praticar, use uma fila (`queue.Queue`), `concurrent.futures.ThreadPoolExecutor` ou faça sequencial.
- Não há pausa nem limite entre requisições; respeite `robots.txt`, os termos do site e evite sobrecarregar o servidor.
- Regex de telefone é frágil para variações de formato; teste com casos reais e normalize os dados.

## Como validar

```bash
cd Cursos/Solyd/Python/04-Caller
./bin/python main.py
cat telefones.csv
```

O script depende de `requests` e `beautifulsoup4`, listados em `requirements.txt` e instalados no venv do módulo.

## Links relacionados

- [[Consumo de API com requests]]
- [[Tratamento de Exceções em Python]]
