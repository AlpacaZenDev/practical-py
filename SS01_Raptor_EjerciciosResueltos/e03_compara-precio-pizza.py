""""
EJERCICIO 3:Es martes en la noche y su equipo de computación deciden
quedarse a estudiar por la noche para su examen final, pero el hambre lo
invade.Una pizza suena bien, pero ustedes tienen poco dinero, por lo que llaman
a varias pizzerías para comparar precios.Uno llama a la pizzería VanGo, que
venden una pizza redonda de 20 cm de diámetro, con dos ingredientes, por 8.99
dólares. Otro estudiante llama a un lugar llamado Venecia y descubre que
tienen una pizza cuadrada de 25 cm por lado a 11.99 dólares ¿cuál de las dos
pizzas sería la mejor opción?
Deciden analizar un programa rápido para comparar los precios de las pizzas.
Desarrollar el algoritmo y el diagrama de flujo de dicho programa.
"""
import math
from decimal import Decimal
PI = 3.14

def valida_precio(mensaje):
    while True:
        try:
            precio = Decimal(input(mensaje))

            if not math.isfinite(precio) or precio < 0:
                print("Error! Ingrese un número válido.")
                continue

            return precio

        except ValueError: #! Cuando se ejecuta esta línea??? → debug
            print("Error! Ingrese un número válido.")

def valida_medida(mensaje):
    while True:       
        try:
            medida = float(input(mensaje))
            if not math.isfinite(medida) or medida < 0:
                print("Error! Ingrese un número válido.")

            return medida

        except ValueError:
            print("Error! Ingrese un número válido.")
            

def calcula_area_circular(diametro):
    return PI * (diametro * 0.5) ** 2

def calcula_area_cuadrada(lado):
    return lado ** 2

def calcula_precio_cm2(area, precio):
    precio_cm2 = precio / area;
    return precio_cm2

def mejor_opcion(precio_cm2_venecia, precio_cm2_vango):
    return precio_cm2_venecia < precio_cm2_vango

def mostrar_resultado(mejor_opcion):
    return 'Pizza Venecia' if mejor_opcion else 'Pizza Vango'


#! Controlador
def main():
    precio_venecia = valida_precio("Precio pizza Venecia: ")
    medida_venecia = valida_medida("Medida pizza Venecia: ")
    precio_vango = valida_precio("Precio pizza VanGo: ")
    medida_vango = valida_medida("Diametro pizza VanGo: ")
    area_venecia = calcula_area_cuadrada(medida_venecia)
    area_vango = calcula_area_circular(medida_vango)
    tupla_venecia = (area_venecia, precio_venecia)
    tuppla_vango = (area_vango, precio_vango)
    precio_cm2_venecia = calcula_precio_cm2(*tupla_venecia)
    precio_cm2_vango = calcula_precio_cm2(*tuppla_vango)
    opcion = mejor_opcion(precio_cm2_venecia, precio_cm2_vango)
    resultado = mostrar_resultado(opcion)
    print(f'Precio por cm2: Venecia → S/{precio_cm2_venecia:.3f} | Vango → S/{precio_cm2_vango:.3f}')
    print(f'La mejor opción de compra es {resultado}')

main()

    