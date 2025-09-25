def troca_letras(texto):
    texto = texto.upper()
    texto = texto.replace("A", "4")
    texto = texto.replace("B", "8")
    texto = texto.replace("E", "3")
    texto = texto.replace("I", "1")
    texto = texto.replace("O", "0")
    texto = texto.replace("T", "7")
    return texto
print(troca_letras("O meu Santos voltar a ganhar"))
print(troca_letras("O tralalero tralala é mais fraco que o Tun Tun sahur"))