"""
Diseñar un diagrama de flujo que pida tres calificaciones, las analice y
determine que el alumno aprobó o reprobó.El diagrama deberá solicitar los
datos necesarios y mostrar el resultado para considerar aprobado un alumno.
Sus calificaciones deben de cumplir las siguientes reglas: 
- El promedio de las tres calificaciones deben ser mayor de 6.0
- Ninguna de las calificaciones individuales deben ser menor a 6.0
"""

import math

#! Entrada de datos/Validación (Parte de la Lógica de negocio)
def validar_nota(message):
    while True:
        try:
            nota = float(input(message))

            if not math.isfinite(nota) or nota < 0 or nota > 10:
                print("Error! Ingresa un número válido.")
                continue

            return nota

        except ValueError:
            print("Error! Ingresa un número válido.")

#! Lógica de dominio (Cálculo)
def calcular_promedio(notas):
    return sum(notas)/len(notas)

#! Lógica de negocio
def es_aprobado(promedio, notas):
    return promedio > 6.0 and min(notas) >= 6

#! Presentación
def obtener_estado(aprobado): #se elige 'aprobado' pues sugiere que el parámetro recibido es booleano
    return 'Aprobado' if aprobado else 'Reprobado'

#! Controlador/Orquestación
def main():
    n1 = validar_nota("Primera nota? ")
    n2 = validar_nota("Segunda nota? ")
    n3 = validar_nota("Tercera nota? ")
    notas = (n1, n2, n3)  #Se usa una tupla porque es una solución más limpia 
    promedio = calcular_promedio(notas)
    aprobado = es_aprobado(promedio, notas)
    estado = obtener_estado(aprobado)
    print(f'El alumno tiene un promedio final de {promedio:.2f}')
    print(f'Su estado es {estado}')

if __name__ == "__main__":
    main()



