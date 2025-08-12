##Víctor Andree Esparza Martínez - 250183
#Programa 38: Calcular la suma de los números enteros del 1 al 100

num=0
suma=0
print("Se sumaran los numeros del 1 al 100")
for i in range(1, 101):

    num+=1
    suma=num+suma

print(f"La suma total de los numeros del 1 al 100 es: {suma} ")