def es_palindromo_matematico(n):
    if n < 0: return False
    original = n
    invertido = 0
    
    while n > 0:
        ultimo_digito = n % 10
        invertido = (invertido * 10) + ultimo_digito
        n = n // 10
        
    return original == invertido

print(es_palindromo_matematico(1551)) # True