#Encontrar o menor número em uma lista
def menor_numero(lista):
    if not lista:
        return None
    menor = lista[0]
    for num in lista:
        if num < menor:
            menor = num
    return menor

print(menor_numero([3, 5, 7, 2, 8]))
print(menor_numero([10, 20, 30]))