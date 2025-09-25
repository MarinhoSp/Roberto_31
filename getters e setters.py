class Pessoa:
    def __init__(self, nome, idade, cpf):
        self._nome = nome
        self._idade = idade
        self.__cpf = cpf # Atributo "privado" (por convenção)
    def get_nome(self): #Retorna
        return self._nome
    def set_nome(self, nome): #Modifica
        self.nome = nome
        return f"O nome foi alterado para {self.nome}"
    def get_cpf(self):
        return self.__cpf
pessoa_1 = Pessoa("Pedro", 16, 2222222222)
print(pessoa_1.get_nome())
print(pessoa_1.set_nome(input("Digite um novo nome:")))
print(pessoa_1.get_cpf())

