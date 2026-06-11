#Verificar se a sequência está ordenada de forma crescente
def esta_ordenada(lista):
    return lista == sorted(lista)

print(esta_ordenada([1, 2, 3, 4, 5]))
print(esta_ordenada([5, 3, 2, 1]))