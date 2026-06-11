#Transposta de uma matriz (lista de listas)
def transposta(matriz):
    return [list(linha) for linha in zip(*matriz)]

matriz = [ [1, 2, 3], [4, 5, 6] ]
print(transposta(matriz))