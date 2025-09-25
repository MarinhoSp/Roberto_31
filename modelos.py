# def media (n1,n2):
# return (n1 + n2):
# print(media(n1=5, n2=4))

# def somar_todos(*args):
#     print(args)
#     return sum(args)
# print(somar_todos(1, 2, 3))

# def media(*args):
#     media = sum(args)/len(args)
#     return media
# print(f"A media das notas é: {media(5,6,7)}")
# print(f"A media das notas é: {media(5,6,7,8)}")
# print(f"A media das notas é: {media(5,6)}")

def media(nome, idade, *args):
    media = sum(args)/len(args)
    print(f"O aluno(a) {nome}, com idade {idade}, teve a média {media}")
media("Roberto", 17, 5, 6, 7, 5)
media("Ana", 16, 5, 4, 9)
media("José", 15, 3, 6, 9)
