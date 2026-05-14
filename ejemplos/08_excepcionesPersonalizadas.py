class SaldoInsuficienteError(Exception):
    """Se lanza cuando se intenta retirar mas dinero del disponible."""

    def __init__(self, saldo, cantidad):
        self.saldo = saldo
        self.cantidad = cantidad
        self.deficit = cantidad - saldo
        mensaje = f"No hay suficiente saldo. Saldo:{saldo}, Cantidad solicitada:{cantidad}"
        super().__init__(mensaje)


def retirar(cuenta, cantidad):
    if cantidad > cuenta.saldo:
        raise SaldoInsuficienteError(cuenta.saldo, cantidad)
    cuenta.saldo -= cantidad
    return cuenta.saldo


# Ejemplo practico: Validacion de entrada de usuario
def obtener_edad():
    while True:
        try:
            entrada = input("Introduce tu edad: ")

            if not entrada.strip():
                raise ValueError("La entrada no puede estar vacia")

            edad = int(entrada)

            if edad < 0:
                raise ValueError("La edad no puede ser negativa")

            if edad > 120:
                raise ValueError("La edad parece demasiado alta")

            return edad

        except ValueError as e:
            if str(e).startswith("invalid literal for int"):
                print("Por favor, introduce un numero valido")
            else:
                print(f"Error:{e}")

# Uso
try:
    edad_usuario = obtener_edad()
    print(f"Tu edad es:{edad_usuario}")
except KeyboardInterrupt:
    print("\nOperacion cancelada por el usuario")
