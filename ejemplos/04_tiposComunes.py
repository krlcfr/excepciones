# ZeroDivisionError
try:
    resultado = 5 / 0
except ZeroDivisionError:
    print("No es posible dividir entre cero")


# OverflowError
try:
    resultado = 10.0 ** 1000000
except OverflowError:
    print("El numero es demasiado grande para ser representado")


# TypeError
try:
    resultado = "42" + 10
except TypeError:
    print("No se pueden sumar tipos diferentes")


# ValueError
try:
    numero = int("abc")
except ValueError:
    print("La cadena no representa un numero valido")


# IndexError
try:
    lista = [1, 2, 3]
    elemento = lista[10]
except IndexError:
    print("El indice esta fuera del rango de la lista")


# KeyError
try:
    diccionario = {"nombre": "Ana", "edad": 25}
    valor = diccionario["telefono"]
except KeyError:
    print("La clave 'telefono' no existe en el diccionario")


# FileNotFoundError
try:
    with open("archivo_inexistente.txt", "r") as archivo:
        contenido = archivo.read()
except FileNotFoundError:
    print("El archivo no existe")


# PermissionError
try:
    with open("/etc/passwd", "w") as archivo:
        archivo.write("datos")
except PermissionError:
    print("No tienes permisos para modificar este archivo")


# AttributeError
try:
    texto = "Hola"
    longitud = texto.size
except AttributeError:
    print("El objeto string no tiene el atributo 'size'")


# NameError
try:
    print(variable_no_definida)
except NameError:
    print("La variable no esta definida")


# ImportError
try:
    import biblioteca_inexistente
except ImportError:
    print("No se pudo importar el modulo")


# ModuleNotFoundError
try:
    import modulo_que_no_existe
except ModuleNotFoundError:
    print("El modulo no existe")


# Jerarquia de excepciones
try:
    resultado = int("abc") / 0
except Exception as e:
    print(f"Se produjo un error:{type(e).__name__}")
    print(f"Descripcion:{e}")


# Identificando el tipo de excepcion
try:
    resultado = eval(input("Introduce una expresion: "))
except Exception as e:
    print(f"Error de tipo:{type(e).__name__}")
    print(f"Descripcion:{e}")
