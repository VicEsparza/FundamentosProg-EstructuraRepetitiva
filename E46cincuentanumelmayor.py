#Víctor Andree Esparza Martínez - 250183
#Programa 41: Programa que lea 50 números e imprima el número mayor

#Definimos numeromayor como cero para compararlo con el primer numero que ingresemos, de esta forma de reemplazara por este y podremos seguir con el resto de las comparaciones
numeromayor=0
sumatotal=0
#El ejercicio pide 50 pero por ser mas practicos al hacer la prueba lo cambiaremos a 10
print("Ingresa 50 numeros, para identificar el mayor")

for i in range (10):

    numero=int(input("\nIngresa tu numero:"))
    #Como extra agregaremos otra funcion, lo colocamos en este lugar para que la suma ocurra independientemente de si se cumple la condicion o no
    sumatotal+=numero
    if numero>numeromayor:
        numeromayor=numero


#Imprimimos resultados
print(f"\nLa suma total de los numeros fue:{sumatotal}")
print(f"El numero mayor es:{numeromayor}")
