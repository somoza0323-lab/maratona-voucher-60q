#Soma dos números que estão em índices pares
def soma_indices_pares(lista):
    return sum(lista[i] for i in range(len(lista)) if i % 2 == 0)

print(soma_indices_pares([1, 2, 3, 4, 5, 6]))