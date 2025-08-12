#Víctor Andree Esparza Martínez - 250183
#Programa 43: Sacar promedio y dar el nombre del usuario

#Definimos como 0 la variable, con esto al principio no reduciremos el valor de "letra"
sigletra=0

#Repetiremos nuestra accion un total de 26 veces
for i in range (26):
    
    #Con chr() basado en el sistema ASCII convertiremos el digito que ingresemos en el parentesis en una letra, ademas de eso restaremos el valor contenido en "sigletra"
    #Siendo 90 el valor para Z en cada iteracion sumaremos a sigletra y se lo restaremos, con eso se imprimira de dorma descendente el resto de letras del abecedario
    letra=chr(90-sigletra)
    print(letra)
    sigletra+=1

print("Este fue el abecedario.")