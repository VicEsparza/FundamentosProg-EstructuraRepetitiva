#Víctor Andree Esparza Martínez - 250183
#Programa 44: Pedir los puntos de contaminacion, sacar el promedio e indicar cual fue el mayor y cual el menor

#Definimos nuestras variables
sumatotal=0
numeromayor=0
numeromenor=0

#Se pide ingresar el valor de 25 autos por lo tanto ese sera el numero de iteraciones
for i in range(25):

    puntoscontaminante= float(input("\nIngresa el numero de puntos de contaminacion:"))

    #Compararemos el numero insertado con el numero anterior y lo sustituiremos ya sea por el mayor o menor
    if puntoscontaminante>numeromayor:
        numeromayor=puntoscontaminante
    
    else:
        numeromenor=puntoscontaminante

    sumatotal+=puntoscontaminante
#Con los numeros sumados lo dividimos entre el numero de entradadas y sacamos el promedio
promedio=sumatotal/25

print(f"\nEl promedio de los puntos de contaminacion es {promedio: .2f}")
print(f"\nEl mayor puntaje fue {numeromayor}")
print(f"El menor puntaje fue: {numeromenor}")
