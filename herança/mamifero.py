from animal import Animal
class Mamifero(Animal):
    def __init__(self, mama, nome, raca, genero):
        self.mama = mama
        super().__init__(nome, raca, genero)