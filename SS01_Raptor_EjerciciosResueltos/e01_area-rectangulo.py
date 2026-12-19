
"""
Diseñar un diagrama de flujo para calcular y mostrar el área de un rectángulo. El
diagrama deberá de solicitar los datos necesarios y mostrar el resultado
"""

import math

# Definición de la clase
class Figure:
    def __init__(self, height, base):
        self.height = height
        self.base = base

    def area(self):
        return self.height * self.base;


# Validación de valores ingresados
def validar_numero(message):
    while True:
        try:
            num = float(input(message))

            if not math.isfinite(num) or num <= 0:
                print("Error! Ingresa un número positivo y finito.")
                continue

            return num

        except ValueError:
            print("Error! Ingresa un número válido")

h = validar_numero("Altura: ")
b = validar_numero("Base: ")
area = Figure(h,b).area()

print(f"El área es {area:.2f} u²")
