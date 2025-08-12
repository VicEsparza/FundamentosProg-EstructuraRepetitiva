#Víctor Andree Esparza Martínez - 250183
#Programa 46: Programa que calcule el promedio de un "n" numero de alumnos

n=int(input("Ingresa el numero el numero de alumnos:"))
alumnos=0
suma=0
#Usaremos "n" para definir hasta cuando terminara nuestro ciclo, cuando alumnos alcance ese valor terminara esa operacion.
while alumnos < n:
    alumnos+=1

    calificacion= int(input(f"Ingresa la calificacion del alumno {alumnos} :"))
    suma+=calificacion

#Imprimimos nuestro resultado
promedio=suma/n
print(f"El promedio de {n} alumnos es de {promedio}.")