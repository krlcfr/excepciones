def obtener_edad():
    while True:
        try:
            edad = int(input("Cual es tu edad? "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            return edad
        except ValueError:
            print("Por favor, introduce un numero entero.")

# Uso de la funcion
edad_usuario = obtener_edad()
print(f"Tu edad es:{edad_usuario}")
