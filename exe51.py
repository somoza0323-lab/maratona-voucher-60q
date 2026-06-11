#Soma dos números ímpares de 1 até n
def soma_impares(n):
    return sum(i for i in range(1, n + 1) if i % 2 != 0)

print(soma_impares(10))


