#Soma acumulada de uma lista
def soma_acumulada(lista):
    resultado = []
    soma_atual = 0
    for num in lista:
        soma_atual += num
        resultado.append(soma_atual)
    return resultado

print(soma_acumulada([1, 2, 3, 4]))