def encontrar_extremos(lista):
    if not lista:
        return None, None

    # Inicializamos con el primer elemento
    maximo = lista[0]
    minimo = lista[0]

    for numero in lista:
        # Lógica para el máximo
        if numero > maximo:
            maximo = numero
        
        # Lógica para el mínimo
        if numero < minimo:
            minimo = numero
            
    return maximo, minimo

# Prueba
numeros = [15, 2, 34, 8, -5, 21]
v_max, v_min = encontrar_extremos(numeros)

print(f"El valor máximo es: {v_max}")
print(f"El valor mínimo es: {v_min}")

def calcular_longitud(cadena):
    contador = 0
    
    for caracter in cadena:
        contador += 1
        
    return contador

# Prueba
mi_texto = "Face Shield"
longitud = calcular_longitud(mi_texto)

print(f"La longitud de '{mi_texto}' es: {longitud}")

def calcular_longitud(cadena):
    contador = 0
    
    for caracter in cadena:
        contador += 1
        
    return contador

# Prueba
mi_texto = "madam saransasu"
longitud = calcular_longitud(mi_texto)

print(f"La longitud de '{mi_texto}' es: {longitud}")