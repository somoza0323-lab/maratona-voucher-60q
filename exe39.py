#Soma dos dígitos de um número inteiro
def soma_digitos(numero):
    return sum(int(digito) for digito in str(abs(numero)))

print(soma_digitos(12345))