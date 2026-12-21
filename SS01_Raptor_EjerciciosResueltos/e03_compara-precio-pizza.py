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

def valida_precio(mensaje):
    pass

def valida_medida(mensaje):
    pass

def calcula_area_circular():
    pass

def calcula_area_cuadrada():
    pass

def calcula_precio_cm2(area, precio):
    precio_cm2 = area * precio;
    return precio_cm2

def mejor_opcion(precio_cm2_a, precio_cm2_b):
    return precio_cm2_a > precio_cm2_b

def mostrar_resultado():
    pass 

#! Controlador
def main():
    venecia_precio = valida_precio("Precio pizza Venecia: ")
    venecia_medida = valida_medida("Medida pizz Venecia: ")
    vango_precio = valida_precio("Precio pizza VanGo: ")
    vango_medida = valida_medida("Diametro pizza VanGo: ")
    venecia_area = calcula_area_cuadrada(venecia_medida)
    vango_area = calcula_area_circular(vango_medida)
    venecia_tupla = (venecia_area, venecia_precio)
    vango_tupla = (vango_area, vango_precio)
    venecia_precio_cm2 = calcula_precio_cm2(*venecia_tupla)
    vango_precio_cm2 = calcula_precio_cm2(*vango_tupla)
    mejor_opcion(venecia_precio_cm2, vango_precio_cm2)




    