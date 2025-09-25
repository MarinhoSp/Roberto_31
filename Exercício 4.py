def codeNome (nome, sobrenome):
    tresPrimeiras = nome [:3]
    tresUltimas = sobrenome [-3:]
    codenome = tresPrimeiras + tresUltimas
    return codenome
nome = input("Digite seu nome: ")
sobrenome = input("Digite seu sobrenome: ")
codenome = codeNome(nome, sobrenome)
print(codenome)