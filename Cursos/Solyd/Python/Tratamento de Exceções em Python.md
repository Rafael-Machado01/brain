---
tags: [curso, python, solyd, fundamentos, excecoes]
tipo: curso
fonte: "Solyd"
---

# Tratamento de Exceções em Python

## O que é

Quando algo dá errado em tempo de execução — divisão por zero, chave inexistente, arquivo ausente — o Python levanta uma **exceção**. Sem tratamento, o programa para e mostra o traceback. Com `try/except` é possível capturar o erro, mostrar uma mensagem amigável ou tentar uma alternativa.

## Estrutura

```python
try:
    resultado = operacao()
except ValueError as erro:
    print("Valor inválido:", erro)
except (ZeroDivisionError, TypeError) as erro:
    print("Operação inválida:", erro)
else:
    print("Deu tudo certo:", resultado)
finally:
    print("Sempre executa")
```

Ordem de execução:

1. `try`: tenta executar o bloco.
2. Se ocorrer uma exceção, o Python procura o primeiro `except` compatível.
3. Se nenhuma exceção ocorrer, o bloco `else` é executado.
4. `finally` executa sempre, com ou sem erro.

## Exemplo do curso

Em `Cursos/Solyd/Python/Fundamentos/try-except.py`:

```python
def divisao(n1, n2):
    try:
        return n1 / n2
    except Exception as e:
        print("Divisão Inválida!")
        print(e)

divisao(0, 0)
```

`divisao(0, 0)` gera `ZeroDivisionError`. O `except` captura, imprime a mensagem amigável e a mensagem original (`division by zero`). Como o `return` está dentro do `try`, a função devolve `None` quando ocorre erro.

## Boas práticas

- Capture exceções específicas (`ZeroDivisionError`, `KeyError`, `ValueError`, `FileNotFoundError`) quando possível; isso deixa o código previsível e não esconde bugs.
- Evite `except:` vazio (*bare except*): ele captura até `KeyboardInterrupt` e `SystemExit`, além de mascarar erros de programação. Prefira `except Exception as e:` e registre ou trate `e`.
- Não use exceção como fluxo normal: valide antes quando a regra é esperada (ex.: `if contato in AGENDA:`).
- Use `finally` ou o gerenciador `with` para liberar recursos; `with open(...)` fecha o arquivo automaticamente.

## Onde aparece no curso

- `01-Agenda/agenda.py`: `remove_contact` usa `AGENDA.pop(contact)` dentro de `try/except` para avisar quando o contato não existe. Veja [[Agenda de Contatos]].
- `02-Pokemon/People.py`: `escolherPokemon` captura erro de `int(option)` e de índice da lista. Veja [[POO em Python — Pokemon]].
- `02-Pokemon/main.py`: `salvar_jogo` e `carregar_jogo` capturam `Exception` ao ler e gravar o arquivo de `pickle`.

## Como validar

```bash
cd Cursos/Solyd/Python/Fundamentos
python3 try-except.py
```

Saída esperada:

```text
Divisão Inválida!
division by zero
```

Teste também mentalmente `divisao(10, 2)`: retorna `5.0` sem passar pelo `except`.

## Links relacionados

- [[Estruturas de Dados em Python]]
- [[Agenda de Contatos]]
- [[POO em Python — Pokemon]]
