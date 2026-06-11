#Calcular o número de vogais em uma string
def contar_vogais(texto):
    vogais = "aeiouAEIOUáéíóúÁÉÍÓÚâêîôûÂÊÎÔÛãõÃÕ"
    return sum(1 for char in texto if char in vogais)

print(contar_vogais("Programação"))