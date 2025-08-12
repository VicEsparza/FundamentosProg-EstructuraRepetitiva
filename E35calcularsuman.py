#Víctor Andree Esparza Martínez - 250183
#Programa 36: Calcular la suma de "n" numeros

#Definimos el valor de la variable suma y le pedimos al usuario nos induque cuantos numeros se van a ingresar
suma=0
n= int(input("Indique el numero de numeros que se van a sumar:"))

#Mostramos al usuario la cantidad de numeros que sumaran
print(f"\nSe sumaran {n} numeros")

#Sumaremos 'n' cantidad de numeros por lo que le pedimos al programa que repita la accion con range(n)
for i in range(n):

    #Ingresamos nuestro numero y lo sumamos
    num=float(input(f"\nIngrese el numero {i+1}: "))
    suma+=num

#Imprimimos nuestro resultado
print(f"\nLa suma total de tus {n} numeros es: {suma: .2f}")