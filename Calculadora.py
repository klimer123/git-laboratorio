import math
from Potencia import potencia
def sumar(a, b):
    return a + b


def restar(a, b):
    return a - b

def multiplicar(a,b):
    return a*b

def dividir(a, b):
    if b == 0:
        return "Error: division por cero"

    return a / b

def raiz (a,b):
    return 


print(sumar(10, 5))
print(restar(10, 5))
print(multiplicar(10,5))
print(dividir(10, 5))
print(potencia(10, 5))
