#Interseção entre duas listas sem repetições
def intersecao_listas(lista1, lista2):
    # O set remove duplicadas automaticamente e faz a interseção rápida
    return list(set(lista1) & set(lista2))

print(intersecao_listas([1, 2, 3, 4], [3, 4, 5, 6]))