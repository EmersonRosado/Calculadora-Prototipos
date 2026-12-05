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


def calcular(operacion, a, b):
    """Ejecuta la operación indicada por su nombre y devuelve el resultado."""
    _simbolo, funcion = OPERACIONES[operacion]
    return funcion(a, b)


def formatear_numero(valor):
    if isinstance(valor, float) and valor.is_integer():
        return str(int(valor))
    return str(round(valor, 6)).rstrip("0").rstrip(".")


def pedir_numero(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Entrada no válida. Escribe un número.")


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

        num1 = pedir_numero("Primer número: ")
        num2 = pedir_numero("Segundo número: ")

        try:
            print("Resultado:", calcular(OPCIONES_MENU[opcion], num1, num2))
        except ZeroDivisionError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()