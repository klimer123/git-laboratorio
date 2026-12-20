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

def raiz (a,b=None):
    return math.sqrt(a)



Parametro1 = int(input('ingresa el primer numero : '))
Parametro2 = int(input('ingresa el segundo numero : '))

print(restar(Parametro1,Parametro2))
print(multiplicar(Parametro1,Parametro2))
print(dividir(Parametro1, Parametro2))
print(potencia(Parametro1, Parametro2))
print(raiz(Parametro1,Parametro2))

