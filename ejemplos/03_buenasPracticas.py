# Mal ejemplo: bloque try demasiado grande
try:
    archivo = open("datos.txt", "r")
    contenido = archivo.read()
    numeros = [int(x) for x in contenido.split()]
    resultado = sum(numeros) / len(numeros)
    print(f"El promedio es:{resultado}")
    archivo.close()
except:
    print("Ocurrio un error")  # Mensaje poco util


# Buen ejemplo: bloques try especificos
try:
    archivo = open("datos.txt", "r")
except FileNotFoundError:
    print("El archivo 'datos.txt' no existe")

try:
    contenido = archivo.read()
    numeros = [int(x) for x in contenido.split()]
except ValueError:
    print("El archivo contiene datos que no son numeros")
    archivo.close()

try:
    resultado = sum(numeros) / len(numeros)
    print(f"El promedio es:{resultado}")
except ZeroDivisionError:
    print("El archivo esta vacio, no se puede calcular el promedio")

archivo.close()
