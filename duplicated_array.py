def eliminar_duplicados_manual(lista):
    unicos = []
    for elemento in lista:
        if elemento not in unicos:
            unicos.append(elemento)
    return unicos

mi_lista = [10, 20, 10, 30, 40, 30]
print(eliminar_duplicados_manual(mi_lista))
# Salida: [10, 20, 30, 40]