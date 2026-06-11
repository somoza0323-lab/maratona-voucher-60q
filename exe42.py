#Retornar a string mais longa de uma lista
def string_mais_longa(lista):
    if not lista:
        return ""
    return max(lista, key=len)

print(string_mais_longa(["casa", "carro", "avião", "controle"]))