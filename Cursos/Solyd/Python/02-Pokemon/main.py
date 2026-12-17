import pickle
from Pokemon import *
from People import *

def choiceInital(player):
    print("Olá {}, você escolherá o pokemon para a sua jornada!".format(player.nome))
    p1 = PokemonEletrico("Pikachu",level=1)
    p2 = PokemonFogo("Charmander", level=1)
    p3 = PokemonAgua("Squirtle", level=1)
    print("Você possui 3 escolhas: ")
    print("1 - ", p1)
    print("2 - ", p2)
    print("3 - ", p3)

    while True:
        option = input("Escolha seu pokemon: ")
        if option == "1":
            player.capturarPokemon(p1)
            break
        elif option == "2":
            player.capturarPokemon(p2)
            break
        elif option == "3":
            player.capturarPokemon(p3)
            break
        else:
            print("Escolha inválida!")

def salvar_jogo(player):
    try:
        with open("database.db", "wb") as arquivo:
            pickle.dump(player, arquivo)
            print("Jogo salvo com sucesso!")
    except Exception as e:
        print("Error: {}".format(e))

def carregar_jogo():
    try:
        with open("database.db", "rb") as arquivo:
            player = pickle.load(arquivo)
            return player
    except Exception as e:
        print("Load não encontrado!")
        print("Error: {}".format(e))

if __name__ == "__main__":
    print("=================================================")
    print("Bem vindo a Pokemon Shell")
    carregar_jogo()
    nome = input("Qual o seu nome? ")
    player = Player(nome)
    print("Olá {} esse mundo é habitado por pokemons, capture o maximo que conseguir! ".format(nome))
    player.mostrarDinheiro()
    if player.pokemons:
        print("Já vi que voce tem alguns pokemons:")
        player.mostrarPokemons()
    else:
        print("Você ainda não tem nenhum pokemon, escolha algum destes: ")
        choiceInital(player)

    print("Agora que voce já possui um pokemon, enfrete seu primeiro inimigo!")
    gary = Inimigo(nome="Gary",pokemons=[PokemonAgua("Squirtle", level=1)])
    player.batalhar(gary)
    while True:
        print("=================================================")
        print("1 - Explorar o mundo")
        print("2 - Batalhar com inimigos")
        print("3 - Salvar jogo")
        print("0 - Sair do jogo")
        op = input("Qual a sua ação?")

        if op == "0":
            print("Fechando o jogo")
            break
        elif op == "1":
            player.explorar()
        elif op == "2":
            inimigoAleatorio = Inimigo()
            player.batalhar(inimigoAleatorio)
        elif op == "3":
            salvar_jogo(player)
        else:
            print("Escolha inválida")


