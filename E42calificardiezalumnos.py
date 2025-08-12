#Víctor Andree Esparza Martínez - 250183
#Programa 42: Sacar promedio y dar el nombre del usuario

#Definimos variables y les asignamos valor
reprobado=0
aprobado=0
sobresaliente=0
usuario=0
print("Bienvenido, aqui podras ver tu promedio y calificaciones. Si tienes promedio mayor a 80 se te considerara sobresaliente.")

#El programa leera y sacara promedio de 10 alumnos por lo que ciclaremos nuestro while hasta que "usuario" alcance el valor de 10
while usuario<10:
    alumno=input("\nIngresa tu nombre:").upper()
    usuario+=1
    c1=float(input(f"\nIngresa tu primera calificacion sin puntos decimales {alumno}:"))
    c2=float(input(f"\nIngresa tu segunda calificacion sin puntos decimales {alumno}:"))
    c3=float(input(f"\nIngresa tu tercera calificacion sin puntos decimales {alumno}:"))
    promedio= (c1+c2+c3)/3
    
    #Aseguramos que nuestro usuario solo coloque calificaciones validas
    if promedio<=100:

        if promedio<60:

            reprobado+=1
            print(f"\n{alumno} tus calificaciones {c1} , {c2} , {c3}")
            print(f"Tu promedio {promedio: .2f} es reprobatorio")

        elif promedio>=60:
        
            aprobado+=1
            print(f"\n{alumno} tus calificaciones {c1} , {c2} , {c3}")
            print(f"Tu promedio {promedio: .2f} es aprobatorio")
            if promedio>=80:
                sobresaliente+=1

    #Encaso de que el usuario ingrese una calificacion no valida, se le indicara y el programa volvera a pedirle la calificacion
    elif promedio>100:
       print(f"\n{alumno} calificaciones y promedio no valido, intenta nuevamente.")

#Imprimimos resultados, indicamos numero de aprobados, reprobados y de alumnos sobresalientes
print(f"\nLa cantidad de alumnos reprobados son:{reprobado}")
print(f"La cantidad de alumnos aprobados son:{aprobado}")
print(f"La cantidad de alumnos sobresalientes con un promedio de 80 o mayor es: {sobresaliente}")


