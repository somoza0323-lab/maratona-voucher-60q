#Maior sequência de caracteres consecutivos iguais
def maior_sequencia(texto):
    if not texto:
        return ""
    
    max_seq = ""
    seq_atual = texto[0]
    
    for i in range(1, len(texto)):
        if texto[i] == texto[i-1]:
            seq_atual += texto[i]
        else:
            if len(seq_atual) > len(max_seq):
                max_seq = seq_atual
            seq_atual = texto[i]
            
    # Checagem final para a última sequência processada
    if len(seq_atual) > len(max_seq):
        max_seq = seq_atual
        
    return max_seq

print(maior_sequencia("aabbccdddde"))
print(maior_sequencia("aaabbbcccc"))