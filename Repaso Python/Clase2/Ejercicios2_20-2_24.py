'''Ejercicio 2.20'''
'''Para la construcción de una aplicación de notas escolares es necesario crear una base de datos con los nombres de los
estudiantes y la nota obtenida en un curso. Para almacenar los datos se le ha pedido que cree un diccionario donde las 
claves sean los nombres de los estudiantes y los valores sean las notas obtenidas. Tenga en cuenta los datos presentados 
en la siguiente tabla'''

calificaciones = {
    "Liliana":4.5,
    "Carmen":3.3,
    "Josefina":4.1,
    "Daniela":4.9,
    "Pedro":2.9,
    "Jose":4.6,
    "Mario":3.3
}

print(type(calificaciones))




'''Ejercicio 2.21'''
'''Aplique la función sorted sobre el diccionario calificaciones. Discuta la necesidad de usar esta función en el
diccionario analizado'''

print(sorted(calificaciones.items()))
# Si se quiere ordenar el diccionario por los valores de las notas (values), se debe utilizar .values porque sino, se ordena de forma 
# alfabetica por las claves (nombres). Además, se debe usar un .reverse para que el orden sea de mayor a menor.
print(sorted(calificaciones.values(), reverse=True))



'''Ejercicio 2.22'''
'''Parece ser que el método pop permite eliminar un elemento de un diccionario. Ejecute la siguiente instrucción:'''
# >>> calificaciones.popitem({'Daniela':4.9}) 

# calificaciones.popitem({"Daniela":4.9})

'''¿Qué interpretación se le puede dar al mensaje de error que nos entrega el intérprete cuando ejecutamos?:'''
#TypeError: popitem() takes no arguments (1 given)
'''¿Cuándo es conveniente aplicar este método?'''

# El método popitem() no recibe argumentos, por lo que al intentar pasarle un argumento, se genera un error de tipo TypeError.
# Este método es conveniente cuando se desea eliminar y devolver un par clave-valor arbitrario de un diccionario, especialmente en
# situaciones donde no se necesita un control específico sobre qué elemento se elimina.




'''Ejercicio 2.23'''
'''Utilice el método ítems sobre el diccionario. ¿qué retorna este método?, ¿qué tipo de estructura de datos parece, una lista?, 
una lista de listas?, ¿una lista de tuplas?. Investigue para más información sobre los objetos de tipo dict_items.'''

print(calificaciones.items())
print(type(calificaciones.items()))

# El método items() retorna una vista de los pares clave-valor del diccionario.
# Esta vista se comporta de manera similar a una lista de tuplas, donde cada tupla contiene una clave y su valor correspondiente.




'''Ejercicio 2.24'''
'''Sobre el diccionario calificaciones aplique el método update verificando los argumentos necesarios para el correcto funcionamiento 
si se quiere modificar la nota asignada a la estudiante Liliana a un valor de 4.7.'''

calificaciones.update({"Liliana":4.7})
print(calificaciones)

# El método update() se utiliza para modificar el valor asociado a una clave específica en el diccionario.
