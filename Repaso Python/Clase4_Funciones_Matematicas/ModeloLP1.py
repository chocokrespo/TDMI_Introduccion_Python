from pulp import *
modelo=LpProblem("Ejemplo_inicial", LpMinimize)

x1=LpVariable("Porcentaje de pollo",0)
x2=LpVariable("Porcentaje de carne",0)

modelo+=0.013*x1 + 0.008*x2

modelo+= x1+x2==100

modelo += 0.1*x1 + 0.2*x2 >= 8.0, "Requerimiento de proteina"
modelo += 0.08*x1 + 0.1*x2 >= 6.0, "Requerimiento de grasa"
modelo += 0.001*x1 + 0.005*x2 >= 2.0, "Requerimiento de fibra"
modelo += 0.002*x1 + 0.005*x2 >= 0.4, "Requerimiento de sal"

modelo.solve
print (modelo)