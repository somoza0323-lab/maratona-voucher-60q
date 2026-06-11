#Números primos até n (sem usar biblioteca math)
def primos_ate_n(n):
    primos = []
    for num in range(2, n + 1):
        primo = True
        for j in range(2, num):
            if num % j == 0:
                primo = False
                break
        if primo:
            primos.append(num)
    return primos

print(primos_ate_n(20))