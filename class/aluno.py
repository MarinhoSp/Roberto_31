from humano import Humano
class Aluno(Humano):
    def __init__(self, nome, rm):
        super().__init__(nome)
        self.rm = rm + ".143"