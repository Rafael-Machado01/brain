---
tags: [index, cursos, python, solyd]
tipo: index
---

# Python — Solyd

Mapa dos módulos de Python do curso. Cada pasta guarda o código da aula; as notas explicam os conceitos e apontam para os arquivos.

| Módulo | Assunto | Código | Notas |
| --- | --- | --- | --- |
| `Fundamentos/` | listas, tuplas, conjuntos, dicionários e exceções | `lista.py`, `tupla.py`, `conjuntos.py`, `dicionario.py`, `try-except.py` | [[Estruturas de Dados em Python]], [[Tratamento de Exceções em Python]] |
| `01-Agenda/` | CRUD de contatos com dicionário aninhado | `agenda.py`, `models.py` | [[Agenda de Contatos]] |
| `02-Pokemon/` | POO, herança, polimorfismo e pickle | `Pokemon.py`, `People.py`, `main.py` | [[POO em Python — Pokemon]] |
| `03-Api/` | requisição HTTP e leitura de JSON | `api/countries.py` | [[Consumo de API com requests]] |
| `04-Caller/` | scraping de anúncios e extração de telefones | `main.py` | [[Web Scraping com BeautifulSoup]] |
| `05-Bot_Bitcoin/` | WebSocket em tempo real | `main.py` | [[WebSocket — Bot Bitcoin]] |

## Observações

- `03-Api/`, `04-Caller/` e `05-Bot_Bitcoin/` têm ambiente virtual (`bin/`, `lib/`, `pyvenv.cfg`) misturado com o código; o arquivo principal fica na raiz de cada módulo.
- `02-Pokemon/database.db` é um save gerado com `pickle`, não um banco SQL.

> [!warning] Chave de API exposta
> `Cursos/Solyd/Python/03-Api/api/countries.py` contém uma chave de API hardcoded. Ela não é reproduzida nas notas: o ideal é revogar a chave atual e passar a usar variável de ambiente.
