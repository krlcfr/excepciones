# Uso basico de raise
def dividir(a, b):
    if b == 0:
        raise ZeroDivisionError("No se puede dividir entre cero")
    return a / b

try:
    resultado = dividir(10, 0)
except ZeroDivisionError as e:
    print(f"Error:{e}")


# Validacion de parametros
def calcular_raiz_cuadrada(numero):
    if numero < 0:
        raise ValueError("No se puede calcular la raiz cuadrada de un numero negativo")
    return numero ** 0.5


# Estados imposibles
def procesar_respuesta(respuesta):
    if respuesta.codigo == 200:
        return respuesta.datos
    elif respuesta.codigo == 404:
        return None
    else:
        raise RuntimeError(f"Codigo de respuesta no manejado:{respuesta.codigo}")


# Precondiciones no cumplidas
def retirar_dinero(cuenta, cantidad):
    if not cuenta.esta_activa:
        raise ValueError("La cuenta no esta activa")

    if cantidad <= 0:
        raise ValueError("La cantidad debe ser positiva")

    if cantidad > cuenta.saldo:
        raise ValueError("Saldo insuficiente")

    cuenta.saldo -= cantidad
    return cuenta.saldo


# ValueError
def establecer_edad(edad):
    if not isinstance(edad, int):
        raise TypeError("La edad debe ser un numero entero")
    if edad < 0 or edad > 150:
        raise ValueError("La edad debe estar entre 0 y 150 anos")
    return edad


# TypeError
def concatenar(texto, repeticiones):
    if not isinstance(texto, str):
        raise TypeError("El primer argumento debe ser una cadena de texto")
    if not isinstance(repeticiones, int):
        raise TypeError("El segundo argumento debe ser un numero entero")
    return texto * repeticiones


# RuntimeError
def conectar_a_servidor():
    if not hay_conexion_internet():
        raise RuntimeError("No hay conexion a Internet")


# Relanzando excepciones
def procesar_archivo(ruta):
    try:
        with open(ruta, 'r') as archivo:
            return archivo.read()
    except FileNotFoundError as e:
        print(f"Registrando error:{e}")
        raise


# Encadenando excepciones
def obtener_configuracion(archivo):
    try:
        with open(archivo, 'r') as f:
            return f.read()
    except FileNotFoundError as e:
        raise ConfigurationError(f"Archivo de configuracion no encontrado:{archivo}") from e


# Buenos practicas: mensajes claros
raise ValueError("La fecha '2023-13-45' no es valida. El formato debe ser YYYY-MM-DD")


# Buenas practicas: excepciones especificas
if not os.path.exists(ruta):
    raise FileNotFoundError(f"No se encontro el archivo:{ruta}")


# Buenas practicas: validacion temprana
def procesar_datos(datos):
    if datos is None:
        raise ValueError("Los datos no pueden ser None")
    if not isinstance(datos, list):
        raise TypeError("Los datos deben ser una lista")
    if len(datos) == 0:
        raise ValueError("La lista de datos no puede estar vacia")

    resultado = []
    for item in datos:
        pass


# Documentacion de excepciones
def conectar_base_datos(host, puerto, usuario, contrasena):
    """
    Establece conexion con la base de datos.

    Args:
        host (str): Direccion del servidor
        puerto (int): Puerto de conexion
        usuario (str): Nombre de usuario
        contrasena (str): Contrasena de acceso

    Returns:
        Conexion a la base de datos

    Raises:
        ConnectionError: Si no se puede establecer la conexion
        AuthenticationError: Si las credenciales son incorrectas
        TimeoutError: Si la conexion tarda demasiado tiempo
    """
    pass
