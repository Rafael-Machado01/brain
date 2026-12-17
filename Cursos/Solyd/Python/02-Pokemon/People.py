import random
from Pokemon import *

NOMES = ["Joao", "Maria", "Ana", "Felipe", "Rony", "Lorena", "Jennifer", "Sabrina"]
POKEMONS = [
    PokemonFogo("Charmander"),
    PokemonEletrico("Pikachu"),
    PokemonAgua("Margicarp"),
    PokemonFogo("Charlizard"),
    PokemonAgua("Latios"),
]
class People:

    def __init__(self, nome=None,pokemons=[],dinheiro=100):
        if nome:
            self.nome = nome
        else:
            self.nome = random.choice(NOMES)


        self.dinheiro = dinheiro
        self.pokemons = pokemons

    def __str__(self):
        return self.nome

    def mostrarPokemons(self):
        if self.pokemons:
            for index,pokemon in enumerate(self.pokemons):
                print(index,pokemon)
        else:
            print("Voce ainda não tem pokemons")


    def capturarPokemon(self,pokemon):
        self.pokemons.append(pokemon)
        print("{} capturou {}".format(self,pokemon))

    def escolherPokemon(self):
        self.mostrarPokemons()
        while True:
            option = input("Escolha seu pokemon: ")
            try:
                escolha = int(option)
                pokemon = self.pokemons[escolha]
                return pokemon
            except:
                print("Escolha inválida")

    def batalhar(self,pessoa):
        print("{} inciou uma batalha com {}".format(self,pessoa))
        pokemon_inimigo = pessoa.escolherPokemon()
        print("Seus Pokemons: ")
        pokemon = self.escolherPokemon()

        if pokemon and pokemon_inimigo:
            while True:
                vitoria = pokemon.atack(pokemon_inimigo)
                if vitoria:
                    print("{} ganhou a batalha".format(self.nome))
                    self.ganharDinheiro(pokemon_inimigo.level * 100)
                    break
                vitoriaInimiga = pokemon_inimigo.atack(pokemon)
                if vitoriaInimiga:
                    print("{} ganhou a batalha".format(pessoa))
                    break
        else:
            print("Essa batalha não pode ocorrer!")

    def ganharDinheiro(self,qtde):
        self.dinheiro += qtde
        print("Você ganhou $ {} ".format(qtde))

    def mostrarDinheiro(self):
        print("Voce possui $ {} ".format(self.dinheiro))

class Player(People):
    tipo = "Player"

    def explorar(self):
        if random.random() <= 0.3:
            selvagem = random.choice(POKEMONS)
            print("Um Pokemon selvagem apareceu! {}".format(selvagem))
            escolha = input("Deseja capturar? S/N")
            if escolha == "s":
                if random.random() >= 0.5:
                    self.capturarPokemon(selvagem)
                else:
                    print("Esse pokemon fugiu!")
            else:
                print("Boa viagem!")
        else:
            print("Essa exploração não deu em nada!")


class Inimigo(People):
    tipo = "Inimigo"

    def __init__(self, nome=None,pokemons=None):
        if not pokemons:
            for i in range(random.randint(1,6)):
                pokemons.append(random.choice(POKEMONS))
        super().__init__(nome,pokemons)

    def escolherPokemon(self):
        if self.pokemons:
            pokemon = random.choice(self.pokemons)
            print("Pokemon escolhido {}".format(pokemon))
            return pokemon
        else:
            print("Esse inimigo não tem pokemons!")



