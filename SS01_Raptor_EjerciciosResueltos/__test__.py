def calcular_promedio(n1, n2, n3):
    return (n1 + n2 + n3) / 3


def es_aprobado(n1, n2, n3):
    promedio = calcular_promedio(n1, n2, n3)
    # return promedio > 6.0 and n1 >= 6.0 and n2 >= 6.0 and n3 >= 6.0
    return promedio > 6.0 and (n1 and n2 and n3) >= 6.0


# Pruebas rápidas
print("Caso 1 (7, 8, 9):", es_aprobado(7, 8, 9))        # Esperado: True
print("Caso 2 (10, 10, 2):", es_aprobado(10, 10, 2))   # Esperado: False (nota < 6.0)
print("Caso 3 (6, 6, 6):", es_aprobado(6, 6, 6))        # Esperado: False (promedio no es > 6.0)
print("Caso 4 (6, 6, 7):", es_aprobado(6, 6, 7))        # Esperado: True