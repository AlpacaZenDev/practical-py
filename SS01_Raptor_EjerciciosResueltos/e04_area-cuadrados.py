"""
Diseñar un diagrama de flujo para calcular y mostrar el área de varios
rectángulos que se pidan.
- El diagrama deberá solicitar los datos necesarios y mostrar el resultado de
cada rectángulo.
- Se detendrá el cálculo de áreas hasta que se detenga
"""

import math

def validar_medida(mensaje):
    while True:
        try:
            medida = float(input(mensaje))

            if not math.isfinite(medida) or medida <= 0:
                print('[!] Error. Ingrese un número válido!')
                continue

            return medida

        except ValueError:
            print('[!] Error. Ingrese un número válido!')

def calcular_area(b, h):
    return round(b * h, 3)


def main():
    while True:
        base = validar_medida("Base? ")
        altura = validar_medida("Altura? ")
        tupla_medidas = (base, altura)
        area = calcular_area(*tupla_medidas)
        print(f'El área de b: {base} y h: {altura} es {area:.3f} u2')
    
        opcion = input('Continuar? (s/n): ').strip().lower()
        if opcion == 'n':
            break

if __name__ == "__main__":
    main()

# TODO: 
# - Probar a depurar
# - Identificar 'capas'

"""
(Nota: para evitar que cualquier tecla distinta de 'n'
continúe el programa, el siguiente paso natural es extraer esa
pregunta a una función desea_continuar(mensaje) que solo devuelva
True para 's' y False para 'n'.)


"""
