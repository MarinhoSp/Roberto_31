# Arquivo item_generico.py (com lacunas para completar):
from item import Item
#aTODO: Implementar a classe ItemGenerico usando herança

class ItemGenerico(Item):

    def __init__(self, nome, quantidade,preco_unitario, categoria):
        # Herança: chamada ao construtor  da classe pai
        super().__init__(nome,quantidade, preco_unitario)
        self.__categoria = categoria
    def mostrar_dados(self):
        # Polimorfismo: Sobrescrever método da classe pai
        total = self.get_total()
        return f"Categoria:{self.__categoria}, Item: {self._Item__nome}, " \
               f"Quantidade:{self._Item__quantidade}, " \
               f"Preço Unitário: R${self._Item__preco_unitario:.2f}," \
               f"Total: R${total:.2f}"




