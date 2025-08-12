#Víctor Andree Esparza Martínez - 250183
#Programa 45: Programa para identificar si un atleta califica en una competencia

mayor16=0
menor16=0
suma=0

#Definimos un numero de iteraciones
for i in range(10):
    minutos= int(input(f"Ingresa tu tiempo en minutos:"))
    suma+=minutos

    #Necesitamos definir 3 condiciones: todas las iteraciones ser menor a 16, solo 1 debe ser mayor o igual a 16, o tener un promedio menor o igual a 15
    if minutos>15:
        mayor16+=1
    else:
        menor16+=1

promedio=suma/10
print(f"Tu promedio de tiempo es: {promedio}")

#En este caso necesitamos que cualquiera de las 3 condiciones se cumplan para conseguir calificar por lo que usamos "or"
if menor16==10 or mayor16<=1 or promedio<=15:
    print(f"Felicidades haz calificado")

else:
    print(f"Lo siento no haz calificado, cambia de profesion")