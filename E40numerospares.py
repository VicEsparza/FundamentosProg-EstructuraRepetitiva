#Víctor Andree Esparza Martínez - 250183
#Programa 40: Imprimir solo los numeros pares del 2 al 1000 y sumarlos

#Definimos nuestras variable
i=2
suma=0

#Le diremos al programa que mientras el valor de i sea menor a 1000 continue realizando el proceso
print("Los numeros pares del 1 al 100 son:")
while i<1002:
    print(f"\n{i}")
    #Durante cada iteracion sumaremos a nuestra variable 2, con esto conseguimos que siempre se impriman numeros pares, podemos lograr lo mismo usando % para solo mostrar el restante pero este proceso es mas sencillo
    i+= 2
    suma+= i
print(f"\nLa suma de todos los numeros pares es de: {suma}")