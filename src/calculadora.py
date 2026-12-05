import math


def sumar(a, b):
    return a + b


def restar(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        raise ZeroDivisionError("No se puede dividir entre cero.")
    return a / b


# Tabla única de operaciones: nombre -> (símbolo, función).
# La usan tanto la versión de consola como la interfaz gráfica.
OPERACIONES = {
    "sumar": ("+", sumar),
    "restar": ("−", restar),
    "multiplicar": ("×", multiplicar),
    "dividir": ("÷", dividir),
}


def convertir_numero(texto, nombre="número"):
    """Convierte un texto a número validando la entrada.

    Acepta coma o punto decimal. Lanza ValueError con un mensaje específico
    si el texto está vacío, no es un número o no es un valor finito (nan, inf).
    """
    limpio = texto.strip().replace(",", ".")
    if not limpio:
        raise ValueError(f"El {nombre} está vacío.")
    try:
        valor = float(limpio)
    except ValueError:
        raise ValueError(f"El {nombre} no es un número válido.") from None
    if not math.isfinite(valor):
        raise ValueError(f"El {nombre} debe ser un número finito (no se admite nan ni inf).")
    return valor


def calcular(operacion, a, b):
    """Ejecuta la operación indicada por su nombre y devuelve el resultado.

    Lanza ZeroDivisionError al dividir entre cero y OverflowError si el
    resultado es demasiado grande para representarse.
    """
    _simbolo, funcion = OPERACIONES[operacion]
    resultado = funcion(a, b)
    if not math.isfinite(resultado):
        raise OverflowError("El resultado es demasiado grande.")
    return resultado


def formatear_numero(valor):
    """Da formato legible a un número sin perder resultados muy pequeños o grandes."""
    if not math.isfinite(valor):
        return str(valor)
    if valor == int(valor) and abs(valor) < 1e15:
        return str(int(valor))
    if abs(valor) < 1e-4 or abs(valor) >= 1e15:
        return f"{valor:.6g}"
    return f"{valor:.6f}".rstrip("0").rstrip(".")


def pedir_numero(mensaje, nombre="número"):
    while True:
        try:
            return convertir_numero(input(mensaje), nombre)
        except ValueError as error:
            print("Entrada no válida:", error)


def mostrar_menu():
    print("\n=== CALCULADORA ===")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")


OPCIONES_MENU = {"1": "sumar", "2": "restar", "3": "multiplicar", "4": "dividir"}


def main():
    while True:
        mostrar_menu()
        opcion = input("Elige una opción (1-5): ").strip()

        if opcion == "5":
            print("Saliendo de la calculadora...")
            break

        if opcion not in OPCIONES_MENU:
            print("Opción no válida. Elige entre 1 y 5.")
            continue

        num1 = pedir_numero("Primer número: ", "primer número")
        num2 = pedir_numero("Segundo número: ", "segundo número")

        try:
            resultado = calcular(OPCIONES_MENU[opcion], num1, num2)
            print("Resultado:", formatear_numero(resultado))
        except (ZeroDivisionError, OverflowError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()