def dividir_numeros():
    exito = False
    resultado = None
    try:
        num1 = input("ingresa un numero: ")
        num2 = input("ingresa otro numero: ")

        num1 = int(num1)
        num2 = int(num2)
        resultado = num1/num2
        exito = True

        return resultado
    
    except ValueError:
        print("ERROR: debes de ingresar un numero valido")

    except ZeroDivisionError:
        print("ERROR: no puedes dividir por cero 0")

    finally:
        if exito:
            print(f"Resultado: {resultado} - Resultado correcto.")
        else:
            print("Has fallado exitosamente.")

  

dividir_numeros()