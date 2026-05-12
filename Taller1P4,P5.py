edades = []
for i in range(5):
    edad = int(input("ingrese las edades:"))
    edades.append(edad)

for edad in edades:
    if edad >= 18:
        print("esta edad es mayor de edad", edad)

print("nombres originales:")
nombres = ["Pedro", "Victor", "Adriana", "Enrique", "Petro"]
for nombre in nombres:
    print(nombre)

print("nombres despues de eliminar el tercer nombre:")
nombres.pop(2)
for nombre in nombres:
    print(nombre)