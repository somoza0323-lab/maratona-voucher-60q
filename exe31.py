#Filtrar apenas números pares de uma lista
def filtrar_pares(lista):
    return [num for num in lista if num % 2 == 0]

print(filtrar_pares([1, 2, 3, 4, 5, 6]))