#Verificar se um número é perfeito
def eh_numero_perfeito(n):
    if n <= 1:
        return False
    return sum(i for i in range(1, n) if n % i == 0) == n

print(eh_numero_perfeito(6))
print(eh_numero_perfeito(28))
print(eh_numero_perfeito(12))