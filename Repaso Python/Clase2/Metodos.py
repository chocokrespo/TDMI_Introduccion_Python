'''Diccionarios, conjuntos, listas y tuplas'''

conjunto1 = {"1", "2", "3", "4", "5"}
conjunto2 = {"a", "b", "c", "d", "e"}

conjunto1.add("6")
conjunto2.add("f")

print(f'El conjunto1 es: {conjunto1} y el conjunto2 es: {conjunto2}')

conjunto2.union(conjunto1)
print(f'La union de los conjuntos es: {conjunto2.union(conjunto1)}')

#Listas
#Métodos de listas
lista1 = ["Edd", "Cristian", "Cardona"]

print(f'La lista1 es: {lista1}')

lista1.extend(["Polo", "Herrera", "Laura"])
print(f'La lista1 extendida es: {lista1}')

#Diccionarios
diccionario1 = {"nombre": "Edd",
                "edad": "23",
                "usuario": "chocockrespo",
                "correo": "edd@correounivalle",
                "estudiante":True
                }

print(type(diccionario1))
print(diccionario1.keys())
print(diccionario1.values())

diccionario1.update({"nombre":"Edilson", "edad":"24", "usuario":"nosoyedd", "correo":"edilson@correounivalle"})
print(diccionario1.values())


#accediendo a un diccionario
curso = {
    "nombre":"TDMI",
    "cantidad":20,
    "cancelar":"si"
    }
print(curso["nombre"])
curso["cancelar"] = "no"
print(curso)
