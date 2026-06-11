#Verificar se uma string é um palíndromo
def eh_palindromo(texto):
    # Remove espaços e coloca tudo em minúsculo para comparar
    texto_limpo = texto.replace(" ", "").lower()
    return texto_limpo == texto_limpo[::-1]

print(eh_palindromo("A base do teto desaba"))