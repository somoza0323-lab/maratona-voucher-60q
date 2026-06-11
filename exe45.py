#Converter número romano para inteiro
def romano_para_inteiro(romano):
    valores = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    total = 0
    anterior = 0
    for char in reversed(romano):
        atual = valores[char]
        if atual >= anterior:
            total += atual
        else:
            total -= atual
        anterior = atual
    return total

print(romano_para_inteiro("XIV"))