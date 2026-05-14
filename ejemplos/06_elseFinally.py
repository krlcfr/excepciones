# La clausula else
try:
    numero = int(input("Introduce un numero: "))
    resultado = 100 / numero
except ValueError:
    print("Debes introducir un numero valido.")
except ZeroDivisionError:
    print("No puedes dividir entre cero.")
else:
    print(f"El resultado es:{resultado}")


# Else con archivos
try:
    archivo = open("datos.txt", "r")
    contenido = archivo.read()
except FileNotFoundError:
    print("El archivo no existe.")
    contenido = ""
else:
    print("Archivo leido correctamente.")
    archivo.close()


# Else con API (ejemplo conceptual)
try:
    datos = obtener_datos_de_api()
    validar_formato(datos)
except ConexionError:
    print("No se pudo conectar con el servidor.")
except FormatoInvalidoError:
    print("Los datos recibidos tienen un formato incorrecto.")
else:
    resultados = procesar_datos(datos)
    guardar_resultados(resultados)


# Finally con archivos
try:
    archivo = open("registro.txt", "w")
    archivo.write("Operacion iniciada\n")
    resultado = 10 / int(input("Introduce un numero: "))
    archivo.write(f"Resultado:{resultado}\n")
except ZeroDivisionError:
    archivo.write("Error: Division por cero\n")
except ValueError:
    archivo.write("Error: Valor no valido\n")
finally:
    archivo.write("Operacion finalizada\n")
    archivo.close()
    print("Proceso completado")


# Finally con base de datos (ejemplo conceptual)
conexion = None
try:
    conexion = conectar_a_base_de_datos()
    datos = conexion.ejecutar_consulta("SELECT * FROM usuarios")
    procesar_datos(datos)
except ConexionError:
    print("Error al conectar con la base de datos")
except ConsultaError:
    print("Error al ejecutar la consulta")
finally:
    if conexion:
        conexion.cerrar()


# Finally restaurando estado (ejemplo conceptual)
modo_original = sistema.obtener_modo()
try:
    sistema.cambiar_modo("mantenimiento")
    realizar_actualizacion()
except ActualizacionError:
    print("La actualizacion fallo")
finally:
    sistema.cambiar_modo(modo_original)


# Finally registrando finalizacion (ejemplo conceptual)
try:
    registrar_inicio("tarea_diaria")
    ejecutar_tarea_diaria()
except Exception as e:
    registrar_error("tarea_diaria", str(e))
finally:
    registrar_finalizacion("tarea_diaria")


# Combinando else y finally
try:
    archivo = open("datos.txt", "r")
    contenido = archivo.read()
except FileNotFoundError:
    print("El archivo no existe, se creara uno nuevo.")
    archivo = open("datos.txt", "w")
    archivo.write("Archivo creado automaticamente")
else:
    print(f"Contenido leido:{contenido}")
finally:
    print("Operacion de archivo completada.")
    archivo.close()


# Orden de ejecucion
def demostrar_orden():
    try:
        print("1. Ejecutando bloque try")
        # x = 1 / 0
    except ZeroDivisionError:
        print("2. Ejecutando bloque except")
    else:
        print("3. Ejecutando bloque else")
    finally:
        print("4. Ejecutando bloque finally")

    print("5. Continuando despues del bloque try")

demostrar_orden()


# Return en try/except/else/finally
def dividir(a, b):
    try:
        resultado = a / b
        return resultado
    except ZeroDivisionError:
        print("Error: Division por cero")
        return None
    finally:
        print("Division finalizada")

print(dividir(10, 2))
print(dividir(10, 0))


# Excepciones en finally
try:
    1 / 0
except ZeroDivisionError:
    print("Capturada division por cero")
finally:
    print("Bloque finally ejecutado")
