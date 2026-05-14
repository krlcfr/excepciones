# Excepciones en Python

## ¿Qué son las excepciones?

Las excepciones son errores que ocurren durante la ejecución de un programa. No son bugs de lógica que uno no ve venir, sino situaciones que el programa detecta en tiempo real y que, si no se manejan, simplemente lo tumban.

Por ejemplo: el usuario escribe una letra donde debía ir un número, o intenta dividir entre cero. El programa no puede continuar con eso, y lanza una excepción. La diferencia entre un programa que revienta y uno que responde bien está en si alguien anticipó esa situación o no.

En Python, el manejo de excepciones se hace con el bloque `try / except / else / finally`.

---

## Diferencia entre `except`, `else` y `finally`

### `except`
Captura el error cuando ocurre. Se puede usar uno genérico o uno específico según el tipo de excepción. Lo ideal es ser específico para saber exactamente qué salió mal.

```python
except ValueError:
    print("Eso no es un número válido.")

except ZeroDivisionError:
    print("No se puede dividir entre cero.")
```

### `else`
Se ejecuta **solo si no hubo ninguna excepción**. Es el bloque del camino feliz: si todo salió bien, entra aquí.

```python
else:
    print("Todo salió perfecto.")
```

### `finally`
Se ejecuta **siempre**, sin importar si hubo error o no. Es útil para cerrar archivos, conexiones, o simplemente dejar un mensaje de cierre. No le importa lo que pasó antes, él corre igual.

```python
finally:
    print("Operación finalizada.")
```

---

## Reto: función `dividir_numeros()`

El reto consistía en construir una función que pidiera dos números al usuario, los dividiera, y manejara correctamente los errores posibles: que el usuario ingresara texto en vez de números, o que intentara dividir entre cero.

### Código final

```python
def dividir_numeros():
    exito = False
    resultado = None

    try:
        num1 = int(input("Ingresa el primer número: "))
        num2 = int(input("Ingresa el segundo número: "))
        resultado = num1 / num2
        exito = True
        return resultado

    except ValueError:
        print("ERROR: debes ingresar un número válido.")

    except ZeroDivisionError:
        print("ERROR: no puedes dividir entre cero.")

    finally:
        if exito:
            print(f"Resultado: {resultado} - Resultado correcto.")
        else:
            print("Has fallado exitosamente.")


dividir_numeros()
```

### Captura de ejecución

![Ejecución del reto](reto.png)

---

## Reflexión personal

Antes de ver esto, yo pensaba que manejar errores era algo opcional, como un extra que uno pone si le sobra tiempo. Pero no. Un programa sin manejo de excepciones es un programa que le falla al usuario en el peor momento posible, sin decirle por qué.

Lo que más me llamó la atención fue el `finally`: no le importa si todo salió bien o si todo se fue al traste, él corre igual.

Y lo del `else` también cambia la forma de pensar el flujo: en vez de meter todo en el `try` y rezar, puedes separar claramente "esto puede fallar" de "esto solo pasa si no falló nada". Eso hace el código más legible y más honesto.

En resumen: manejar excepciones no es escribir más código, es escribir código que respeta al usuario y anticipa la realidad.
