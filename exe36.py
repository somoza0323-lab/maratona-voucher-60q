#Retornar o segundo maior número de uma lista
def segundo_maior(lista):
    # Remove duplicados com set e ordena
    lista_unica = list(set(lista))
    if len(lista_unica) < 2:
        return None
    lista_unica.sort()
    return lista_unica[-2]

print(segundo_maior([10, 20, 4, 45, 99, 99]))