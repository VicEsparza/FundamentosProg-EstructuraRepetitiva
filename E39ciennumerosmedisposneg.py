#Víctor Andree Esparza Martínez - 250183
#Programa 39: Ingresar 100 numeros, determinar cuales son positivos y negativos y sacar su media

#Definimos los valores para nuestras variables y contadores
numero=0
positivo=0
negativo=0
sumap=0
suman=0
n=0
promedioneg=0
promediopos=0

#El ejercicio nos pide 100 pero para ser mas practicos colocamos 10. Con while, repetiremos nuestro proceso hasta que 'n' llegue a 10
while n<10:

    numero=float(input("Ingrese un numero positivo o negativo:"))
    n+=1
    #Para determinar si nuestro numero es negativo o positivo, lo compararemos con 0
    if numero>0:
        print(f"El numero {numero} es positivo.")
        positivo+=1
        sumap+=numero
        promediopos=sumap/positivo
        
    else:
        print(f"El numero {numero} es negativo.")
        negativo+=1
        suman+=numero
        promedioneg=suman/negativo
        


#Imprimimos nuestros resultado, se agrego una funcion de suma extra al final
print(f"\nEl numero total de positivos fueron: {positivo}")
print(f"El numero total de negativos fueron: {negativo}")

print(f"\nEl promedio de los numeros positivos es:{promediopos: .2f}")
print(f"\nEl promedio de los numeros negativos es:{promedioneg: .2f}")
