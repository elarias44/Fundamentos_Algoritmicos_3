nombres = ["Pedro", "Victor", "Adriana", "Enrique", "Petro"]
for nombre in nombres: #lista de nombres y se imprimen
    print(nombre)

notas = []   #se repite 7 veces el pedir la nota
for i in range(7):
        nota = float(input("ingrese la nota del estudiante: "))
        if nota < 0 or nota > 5:   #solo deja poner notas de 0 a 5
            print("Nota incorrecta, debe ser de 0 a 5")
        else:
            notas.append(nota)

if notas:
    print("esta es la nota maxima:",max(notas)) 
    print("esta es la nota minima:",min(notas))    #se muestra en pantalla la nota maxima, minima y l promedio
    print("esta es la nota promedio:", sum(notas)/len(notas))


numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
numeros [4] = 99        #una lista de numeros y cambio el quinto por el 99
for numero in numeros:
     print(numero)

     
