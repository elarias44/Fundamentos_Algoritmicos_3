nombres = ["Pedro", "Victor", "Adriana", "Enrique", "Petro"]
for nombre in nombres:
    print(nombre)

notas = []
for i in range(7):
        nota = float(input("ingrese la nota del estudiante: "))
        if nota < 0 or nota > 5:
            print("Nota incorrecta, debe ser de 0 a 5")
        else:
            notas.append(nota)

if notas:
    print("esta es la nota maxima:",max(notas)) 
    print("esta es la nota minima:",min(notas)) 
    print("esta es la nota promedio:", sum(notas)/len(notas))


numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
numeros [4] = 99
for numero in numeros:
     print(numero)

     