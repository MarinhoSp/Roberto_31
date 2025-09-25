from gato import Gato
from cachorro import Cachorro
class Mestico(Gato, Cachorro):
    def __init__(self, nome, raca, genero, mama):
        super().__init__(nome, raca, genero, mama)