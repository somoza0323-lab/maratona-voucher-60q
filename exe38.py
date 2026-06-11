#Inverter as letras de cada palavra mantendo a ordem das palavras
def inverter_palavras(frase):
    palavras = frase.split(" ")
    palavras_invertidas = [palavra[::-1] for palavra in palavras]
    return " ".join(palavras_invertidas)

print(inverter_palavras("Olá mundo"))