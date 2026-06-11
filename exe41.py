#Contar a frequência de cada caractere na string
def contar_caracteres(texto):
    frequencia = {}
    for char in texto:
        frequencia[char] = frequencia.get(char, 0) + 1
    return frequencia

print(contar_caracteres("abacaxi"))