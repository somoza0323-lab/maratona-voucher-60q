#Remover caracteres duplicados mantendo a ordem original
def remover_duplicados(texto):
    vistos = set()
    resultado = []
    for char in texto:
        if char not in vistos:
            vistos.add(char)
            resultado.append(char)
    return "".join(resultado)

print(remover_duplicados("banana"))