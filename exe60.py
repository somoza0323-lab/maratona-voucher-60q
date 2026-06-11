#Cortar a lista mantendo os elementos até a posição indicada (inclusive)
def cortar_lista(lista, posicao):
    return lista[:posicao + 1]

print(cortar_lista([1, 2, 3, 4, 5], 2))
print(cortar_lista([10, 20, 30, 40], 1))