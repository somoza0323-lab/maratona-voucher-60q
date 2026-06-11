#Produto de dois números usando apenas somas e subtrações
def multiplicacao(a, b):
    # Identifica o sinal do resultado
    positivo = (a > 0) == (b > 0)
    
    a_abs, b_abs = abs(a), abs(b)
    resultado = 0
    for _ in range(b_abs):
        resultado += a_abs
        
    return resultado if positivo else -resultado

print(multiplicacao(6, 7))
print(multiplicacao(-6, 7))
print(multiplicacao(6, -7))
print(multiplicacao(-6, -7))