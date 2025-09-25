# Arquivo item.py (com lacunas para completar):
#aTODO: Crie a classe Item com encapsulamento

class Item:
    def __init__(self, nome, quantidade,preco_unitario):
        # Encapsulamento: atributos
        #privados ou protegidos
            self.__nome = nome
            self.__quantidade = quantidade
            self.__preco_unitario = preco_unitario

    def get_total(self):
        # Abstração: lógica de cálculo
        #separada da interface de uso
        return self.__quantidade * self.__preco_unitario
        self.__preco_unitario



    def mostrar_dados(self):

        # Polimorfismo: método que pode
        #ser sobrescrito
        total = self.get_total()
        return f"Item:{self.__nome}, Quantidade: {self.__quantidade}, Preço Unitário:R${self.__preco_unitario:.2f}, Total: R${total:.2f}"







