#Víctor Andree Esparza Martínez - 250183
#Programa 37: Algoritmo para imprimir los números impares en el rango del 1 al 100

#Definimos nuestra variable
i=1
print("Los numeros impares del 1 al 100 son:")
#Le diremos al programa que mientras el valor de i sea menor a 100 continue realizando el proceso
while i<100:
    
    print(f"{i}")
    #Durante cada iteracion sumaremos a nuestra variable 2, con esto conseguimos que siempre se impriman numeros impares, podemos lograr lo mismo usando % para solo mostrar el restante pero este proceso es mas sencillo
    i+= 2
