# Funciones

#Definicon de una función
#uso de la palabra reservada def
#Nombre de la función
#Parámetros de entrada

def mi_funcion():
    #instrucciones
    return True

#uso
#llamamos a la función entregandole datos en los argumentos
print(mi_funcion())

import random

def mi_aleatorio():
    return random.randint(1,100)

print(mi_aleatorio())

def mi_aleatorio2(a,b):
    return random.randint(a,b)

print(mi_aleatorio2(8,50))


G=90
F=100

def multiples_retornos():
    H=50
    return G,F,H

print(multiples_retornos())
#print(G,F,H) #H no existe fuera de la función, Las variables definidas dentro de una función solo viven dentro de esa función.

#Funciones con parámetros por opcionales
def otra_funcion(a=True):
    return print("Por defedecto será True.", "Actualmente es:", a)

#Llama a la función
otra_funcion(False)