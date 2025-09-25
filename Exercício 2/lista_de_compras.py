# Arquivo lista_de_compras.py (com lacunas para completar):
class ListaDeCompras:
    def __init__(self):
        # Encapsulamento: lista de itensprivada
        self.__itens = []
    def adicionar_item(self, item):
        # Abstração: apenas adiciona oitem sem expor a implementação interna
        self.__itens.append(item)
    def exibir_lista(self):
        for item in self.__itens:
            # Polimorfismo: chamada aométodo mostrar_dados que pode variar
            print(item.mostrar_dados())
    def calcular_total_compra(self):
        total = 0
        for item in self.__itens:
            # Abstração: somar totais semconhecer detalhes de cada item
            total += item.get_total()

        return total