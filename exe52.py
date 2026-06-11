#Verificar se uma string é anagrama de outra
def eh_anagrama(str1, str2):
    return sorted(str1.lower()) == sorted(str2.lower())

print(eh_anagrama("amor", "roma"))
print(eh_anagrama("python", "java"))