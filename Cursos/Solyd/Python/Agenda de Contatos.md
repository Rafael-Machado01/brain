---
tags: [curso, python, solyd, dicionario, crud]
tipo: curso
fonte: "Solyd"
---

# Agenda de Contatos

## Visão geral

`01-Agenda/agenda.py` é um CRUD de contatos no terminal. Os dados ficam em memória, num dicionário de dicionários:

```python
AGENDA = {
    "Nome": {
        "telefone": "0000-0000",
        "email": "nome@exemplo.com",
        "endereço": "Rua Exemplo, 123"
    }
}
```

`models.py` é apenas um exemplo inicial da estrutura; o `agenda.py` não o importa.

## Funções e responsabilidades

| Função | Papel |
| --- | --- |
| `show_contacts()` | Percorre as chaves de `AGENDA` e chama `search_contact` para cada contato |
| `search_contact(contact)` | Imprime nome, telefone e e-mail do contato |
| `insert_contact(contact)` | Pede telefone e e-mail e grava ou substitui o contato no dicionário |
| `remove_contact(contact)` | Remove o contato com `AGENDA.pop`; se não existir, avisa |
| `menu()` | Mostra as opções na tela |
| laço `while True` | Lê a opção do usuário, chama a função correspondente e encerra na opção `6` |

## CRUD no menu

| Operação | Opção | Como funciona |
| --- | --- | --- |
| Create | `3` | `insert_contact(input(...))` cria uma nova chave em `AGENDA` |
| Read | `1` e `2` | `show_contacts()` lista todos; `search_contact(...)` busca um nome |
| Update | `4` | Chama `insert_contact` de novo; o dicionário do contato é sobrescrito |
| Delete | `5` | `remove_contact(input(...))` remove a chave com `pop` |

## Fluxo do programa

```text
início → while True
  ├── menu()
  ├── lê opção
  ├── 1..5 → executa a operação correspondente
  ├── 6 → break
  └── outra → "Opção invalida!"
```

## Pontos de atenção no código atual

- `search_contact` acessa `AGENDA[contact]["telefone"]` diretamente. Se o nome não existir, levanta `KeyError` e o programa para; valide com `if contact in AGENDA:` ou use `.get()`.
- A opção `4 - Editar contato` reutiliza `insert_contact`, que sobrescreve o registro inteiro e só pede telefone e e-mail; o campo `endereço` do contato inicial não é preservado nem exibido.
- `remove_contact` usa `except:` vazio; o ideal é capturar `KeyError`. Veja [[Tratamento de Exceções em Python]].
- Tudo fica na memória: ao fechar o script, os contatos somem. Para persistir seria preciso gravar em JSON, SQLite ou outro formato.
- `search_contact` mostra um separador visual, mas não trata contato inexistente.

## Como validar

```bash
cd Cursos/Solyd/Python/01-Agenda
python3 agenda.py
```

Teste: `1` lista os contatos; `2` + `Rafael` mostra os dados; `3` insere um contato novo; `4` sobrescreve; `5` remove; `6` sai. Buscar um nome inexistente na opção `2` reproduz o `KeyError` descrito acima.

## Links relacionados

- [[Estruturas de Dados em Python]]
- [[Tratamento de Exceções em Python]]
- [[POO em Python — Pokemon]]
