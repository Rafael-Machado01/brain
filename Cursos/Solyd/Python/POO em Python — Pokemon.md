---
tags: [curso, python, solyd, poo, heranca, polimorfismo, pickle]
tipo: curso
fonte: "Solyd"
---

# POO em Python — Projeto Pokemon

## Visão geral

Mini jogo de batalha em terminal dividido em três arquivos:

| Arquivo | Responsabilidade |
| --- | --- |
| `Pokemon.py` | Classe base `Pokemon`, subclasses por tipo (`PokemonEletrico`, `PokemonFogo`, `PokemonAgua`) e lógica de ataque |
| `People.py` | Classe base `People`, `Player` (jogador) e `Inimigo`, com captura, escolha de pokémon e batalha |
| `main.py` | Fluxo do jogo: escolha inicial, menu, batalhas, exploração e salvar/carregar com `pickle` |

## Conceitos de POO aplicados

| Conceito | Onde aparece |
| --- | --- |
| Classe e objeto | `PokemonEletrico("Pikachu", level=1)` cria uma instância |
| Construtor `__init__` | Define `especie`, `level`, `nome`, `ataque` e `vida` |
| Atributo de classe | `tipo = "Fogo"` nas subclasses de `Pokemon`; `tipo = "Player"` em `Player` |
| Herança | `class PokemonFogo(Pokemon)` e `class Player(People)` |
| `super()` | Subclasses chamam `super().atack(alvo)` e `super().__init__(...)` |
| Polimorfismo | `atack(alvo)` é sobrescrito em cada tipo de pokémon; `escolherPokemon()` muda entre `Player` (input) e `Inimigo` (aleatório) |
| Composição | `People` tem uma lista `pokemons`; `Inimigo` recebe sua própria lista |
| Método especial `__str__` | `print(pokemon)` e `format(pokemon)` usam a representação textual |

## Trecho base

```python
class Pokemon:
    def __init__(self, especie, level=None, nome=None):
        self.especie = especie
        self.level = level if level else random.randint(1, 10)
        self.nome = nome if nome else especie
        self.ataque = self.level * 5
        self.vida = self.level * 10

    def atack(self, alvo):
        ataque_efetivo = int(self.ataque * random.random() * 1.3)
        alvo.vida -= ataque_efetivo
        if alvo.vida <= 0:
            return True
        return False
```

```python
class PokemonFogo(Pokemon):
    tipo = "Fogo"

    def atack(self, alvo):
        print("{} Lançou uma bola de fogo em {}".format(self, alvo))
        return super().atack(alvo)
```

A batalha em `People.batalhar` chama sempre `pokemon.atack(...)` e `pokemon_inimigo.atack(...)`, sem precisar saber o tipo concreto — isso é polimorfismo.

## Persistência com `pickle`

`main.py` salva o objeto `Player` inteiro em `database.db`:

```python
import pickle

with open("database.db", "wb") as arquivo:
    pickle.dump(player, arquivo)

with open("database.db", "rb") as arquivo:
    player = pickle.load(arquivo)
```

- O arquivo é binário (`"wb"`/`"rb"`) e contém o objeto serializado, não um banco SQLite — apesar do nome `database.db`.
- `pickle` é prático para salvar objetos Python, mas não é seguro abrir arquivos de origem desconhecida: `pickle.load` pode executar código arbitrário. Use apenas com dados gerados por você.
- Se as classes mudarem de nome ou de módulo, um save antigo pode não carregar mais.

## Pegadinhas no código atual

- Em `main.py`, `carregar_jogo()` é chamado mas o retorno é descartado; em seguida um novo `Player` é criado com o nome digitado. Para continuar um save seria preciso fazer `player = carregar_jogo()` e tratar o caso `None`.
- `People.__init__` tem `pokemons=[]` como argumento padrão mutável. Em Python esse mesmo objeto é compartilhado entre instâncias que usam o padrão; o correto é `pokemons=None` e criar a lista dentro da função.
- `Inimigo.__init__` recebe `pokemons=None` e, quando vazio, chama `pokemons.append(...)`. Com `None` isso gera `AttributeError`; o menu chama `Inimigo()` sem lista, então batalhas aleatórias quebram nesse ponto.
- `POKEMONS` é uma lista global de instâncias prontas; ao capturar ou batalhar, a `vida` desses objetos é alterada e compartilhada entre batalhas.
- `escolherPokemon` usa `except:` vazio; prefira `ValueError` e `IndexError`. Veja [[Tratamento de Exceções em Python]].
- `Pokemon.__str__` acessa `self.tipo`, mas a classe base `Pokemon` não define `tipo`; imprimir um `Pokemon` puro gera `AttributeError`.

## Como rodar

```bash
cd Cursos/Solyd/Python/02-Pokemon
python3 main.py
```

O menu permite explorar, batalhar, salvar (`database.db`) e sair.

## Links relacionados

- [[Estruturas de Dados em Python]]
- [[Tratamento de Exceções em Python]]
- [[POO]]
- [[Encapsulamento]]
