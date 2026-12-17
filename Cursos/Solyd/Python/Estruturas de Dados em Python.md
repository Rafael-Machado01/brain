---
tags: [curso, python, solyd, fundamentos, estruturas-de-dados]
tipo: curso
fonte: "Solyd"
---

# Estruturas de Dados em Python

Python traz quatro coleções embutidas usadas o tempo todo no curso: `list`, `tuple`, `set` e `dict`. Os exemplos práticos estão em `Cursos/Solyd/Python/Fundamentos/`.

## Comparativo rápido

| Estrutura | Sintaxe | Ordem | Mutável | Duplicados | Acesso |
| --- | --- | --- | --- | --- | --- |
| Lista (`list`) | `[1, 2, 3]` | Sim | Sim | Sim | Índice (`lista[0]`) |
| Tupla (`tuple`) | `(1, 2, 3)` | Sim | Não | Sim | Índice (`tupla[0]`) |
| Conjunto (`set`) | `{1, 2, 3}` | Não garantida | Sim | Não | Só pertencimento (`in`) |
| Dicionário (`dict`) | `{"chave": valor}` | Ordem de inserção (Python 3.7+) | Sim | Chaves únicas | Chave (`dic["chave"]`) |

## Lista (`list`)

Sequência ordenada e mutável. Use quando a ordem importa e a coleção vai crescer ou mudar.

```python
array = ["azul", "vermelho", "green"]
array.append("roxo")

for cor in array:
    print(cor)
```

- `append` adiciona no final; `remove`, `pop`, `sort`, `len` e fatiamento também estão disponíveis.
- Os índices começam em `0`; `array[-1]` acessa o último item.

## Tupla (`tuple`)

Sequência ordenada e **imutável**. Use para dados fixos, retorno de múltiplos valores ou quando você quer impedir alterações acidentais.

```python
cores = ("amarelo", "azul", "roxa")
print(cores[0])  # amarelo
```

O arquivo `tupla.py` tenta alterar um item:

```python
cores = ("amarelo", "azul", "roxa")
cores[2] = "vermelho"  # TypeError: 'tuple' object does not support item assignment
```

O Python levanta `TypeError` ao executar. Para mudar, crie outra tupla ou converta para lista com `list(cores)`, altere e volte com `tuple(...)`.

## Conjunto (`set`)

Coleção mutável de elementos únicos, sem ordem garantida e sem acesso por índice.

```python
color_conjunto = {"vermelho", "azul", "verde"}
color_conjunto.add("branca")

for cor in color_conjunto:
    print(cor)
```

- Adicionar um item repetido não duplica; `add` ignora se o elemento já existir.
- Ideal para remover duplicados de uma coleção e testar pertencimento (`"azul" in color_conjunto`).
- Suporta operações de conjunto: união `|`, interseção `&` e diferença `-`.
- Não use `color_conjunto[0]`: conjunto não tem índice.

## Dicionário (`dict`)

Pares **chave → valor**. A chave precisa ser única e *hashable* (strings, números, tuplas com elementos imutáveis); o valor pode ser qualquer objeto, inclusive outro dicionário.

```python
dictionary = {
    "Rafael": 19,
    "Guilherme": 24,
    "João": 20
}

for people in dictionary:
    print(dictionary[people])
```

- Iterar sobre um `dict` percorre as chaves. Para chave e valor juntos use `for nome, idade in dictionary.items():`.
- `dictionary.get("Nome", 0)` evita `KeyError` quando a chave pode não existir.
- Dicionários podem ser aninhados, como na [[Agenda de Contatos]]:

```python
AGENDA = {
    "Nome": {
        "telefone": "...",
        "email": "..."
    }
}
```

## Pegadinhas

- `tupla.py` cai em `TypeError` ao executar: é um exemplo prático de imutabilidade, não um bug de sintaxe.
- Em `dicionario.py`, a variável `people` do `for` é a **chave** (`"Rafael"`), não o objeto completo.
- A ordem de iteração de um `set` pode variar entre execuções; nunca dependa dela.
- Listas e dicionários são mutáveis: tome cuidado ao usá-los como valor padrão de parâmetro de função (veja [[POO em Python — Pokemon]]).

## Como validar

```bash
cd Cursos/Solyd/Python/Fundamentos
python3 lista.py
python3 dicionario.py
python3 conjuntos.py
python3 tupla.py   # deve terminar com TypeError
```

## Links relacionados

- [[Tratamento de Exceções em Python]]
- [[Agenda de Contatos]]
- [[POO em Python — Pokemon]]
