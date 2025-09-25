# Arquivo main.py (com lacunas para completar):
#aTODO: Complete as importações abaixo

from item import Item
from item_generico import ItemGenerico
from lista_de_compras import ListaDeCompras
def main():
    #aTODO: Instanciar ListaDeCompras
    lista = ListaDeCompras()
    #aTODO: Adicionar itens à lista decompras
    lista.adicionar_item(Item("Arroz", 2, 5.50))  # Encapsulamento: Criação de um item comatributos protegidos
    lista.adicionar_item(ItemGenerico("Fejão", 1, 7.20, "Grãos"))# Herança: Item específico herdado da classe Item
    lista.adicionar_item(ItemGenerico("Açucar", 3, 5.20, "Adoçantes"))
    #aTODO: Exibir a lista completa
    lista.exibir_lista()
    #aTODO: Mostrar o valor total dacompra
    print("Total da compra:R$", lista.calcular_total_compra())# Polimorfismo: Uso demétodo comum para diferentes tipos de itens
main()