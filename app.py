class Figura:
    def __init__(self, num_lados, longitud):
        self.num_lados = num_lados
        self. longitud = longitud

    def hallar_perimetro(self):
        return self.num_lados * self.longitud

piramide = Figura(4,8)
print(piramide.hallar_perimetro())

cuadrado = Figura(4,4)
print(cuadrado.hallar_perimetro())

triangulo_equilatero = Figura(3,10)
print(triangulo_equilatero.hallar_perimetro())

hexagono = Figura(6,9)
print(hexagono.hallar_perimetro())
