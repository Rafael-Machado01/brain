import random
class Pokemon:
    def __init__(self,especie,level=None,nome=None):
        self.especie = especie
        if level:
            self.level = level
        else:
            self.level = random.randint(1,10)
        if nome:
            self.nome = nome
        else:
            self.nome = especie

        self.ataque = self.level * 5
        self.vida = self.level * 10


    def __str__(self):
        return "Lvl [" + str(self.level) + "]  " + str(self.especie) + " (" + str(self.tipo) + ")"

    def atack(self,alvo):
        ataque_efetivo = int((self.ataque * random.random() * 1.3))
        alvo.vida -= ataque_efetivo
        print("{} perdeu {} pontos de vida".format(alvo,ataque_efetivo))

        if alvo.vida <= 0:
            print("{} perdeu a batalha".format(alvo))
            return True
        else:
            return False


class PokemonEletrico(Pokemon):
    tipo = "Eletrico"
    def atack(self, alvo):
        print("{} Lançou um raio de trovão em {}".format(self, alvo))
        return super().atack(alvo)

class PokemonFogo(Pokemon):
    tipo = "Fogo"
    def atack(self, alvo):
        print("{} Lançou uma bola de fogo em {}".format(self, alvo))
        return super().atack(alvo)

class PokemonAgua(Pokemon):
    tipo = "Agua"
    def atack(self, alvo):
        print("{} Lançou jato d'águas em {}".format(self, alvo))
        return super().atack(alvo)

