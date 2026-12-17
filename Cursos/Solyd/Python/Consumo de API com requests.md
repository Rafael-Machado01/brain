---
tags: [curso, python, solyd, api, http]
tipo: curso
fonte: "Solyd"
---

# Consumo de API com `requests`

## O que é

Uma API HTTP expõe dados através de requisições. A biblioteca `requests` é usada em `Cursos/Solyd/Python/03-Api/api/countries.py` para buscar países em uma API e percorrer a resposta JSON.

## Fluxo básico

1. Fazer a requisição com URL, método e cabeçalhos.
2. Verificar o status HTTP (`200` = sucesso).
3. Converter o corpo para JSON com `response.json()`.
4. Navegar pelas chaves e usar os dados.

```python
import os
import requests

response = requests.get(
    "https://api.restcountries.com/countries/v5",
    headers={"Authorization": f"Bearer {os.environ['RESTCOUNTRIES_API_KEY']}"},
    timeout=10,
)
response.raise_for_status()  # lança erro em 4xx/5xx

data = response.json()
paises = data["data"]["objects"]

for p in paises:
    print(p["names"]["common"])
```

## Exemplo do curso

O arquivo `Cursos/Solyd/Python/03-Api/api/countries.py` faz a chamada parecida, mas usa a chave do token escrita diretamente no código:

```python
headers={"Authorization": "Bearer <SUA_CHAVE>"}
```

> [!warning] Chave exposta
> O arquivo original contém uma chave real hardcoded. Não copie esse valor para notas, prints ou commits: mova para uma variável de ambiente (como no exemplo acima) e revogue/rotacione a chave atual.

## Pontos de atenção

- Trate erro de rede e status diferente de 200: `requests.get` pode lançar exceção (`RequestException`) e `response.json()` falha se o corpo não for JSON. O exemplo acima usa `raise_for_status()` e `timeout`; o código original não faz essas verificações.
- Use `timeout` para não travar indefinidamente.
- APIs costumam paginar; confira se `objects` traz todos os itens ou só a primeira página.
- `response.json()` devolve listas e dicionários Python comuns; acesse chaves com cuidado (`.get()` quando podem faltar).
- Prefira `requests.Session` quando fizer várias requisições ao mesmo host.

## Como validar

```bash
cd Cursos/Solyd/Python/03-Api/api
./bin/python countries.py
```

Sem uma chave válida a API deve responder com erro (`401`/`403`); com a variável configurada e o código ajustado, ele imprime o nome comum de cada país.

## Links relacionados

- [[Tratamento de Exceções em Python]]
- [[Web Scraping com BeautifulSoup]]
