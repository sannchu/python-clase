def parimpar(a):
    if a % 2 == 0:
        return "Par"
    else:
        return "Impar"


def positivoonegativo(a):
    if a > 0:
        return "Positivo"
    elif a < 0:
        return "Negativo"
    else:
        return "Cero"

def cuadrado(a):
    return a ** 2

def factorialiteracion(a):
    if a < 0:
        return "Error: el factorial no está definido para números negativos."
    elif a == 0 or a == 1:
        return 1
    else:
        resultado = 1
        for i in range(2, a + 1):
            resultado *= i
        return resultado

def factorialrecursividad(a):
    if a < 0:
        return "Error: el factorial no está definido para números negativos."
    elif a == 0 or a == 1:
        return 1
    else:
        return a * factorialrecursividad(a - 1)


def sumadesdeel1hastaN(a):
    if a < 1:
        return "Error: el número debe ser mayor o igual a 1."
    else:
        return sum(range(1, a + 1))

def mostrar_menu():
    print("\n1. Comprobar si es par o inpar")
    print("2. Comprobar si es positivo o negativo")
    print("3. Cuadrado")
    print("4. Calcular el factorial (iteración)")
    print("5. Calcular el factorial (recursividad)")
    print("6. Calcular la suma desde 1 hasta el número.")
    print("7. Salir")



def main():
    while True:
        numero = int(input("Ingrese un número: "))
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            resultado = parimpar(numero)
            print(f"El número {numero} es {resultado}.")
        elif opcion == "2":
            resultado = positivoonegativo(numero)
            print(f"El número {numero} es {resultado}.")
        elif opcion == "3":
            resultado = cuadrado(numero)
            print(f"El número {numero} elevado al cuadrado es {resultado}.")
        elif opcion == "4":
            resultado = factorialiteracion(numero)
            print(f"El factorial de {numero} es {resultado}.")
        elif opcion == "5":
            resultado = factorialrecursividad(numero)
            print(f"El factorial de {numero} es {resultado}.")
        elif opcion == "6":
            resultado = sumadesdeel1hastaN(numero)
            print(f"La suma desde 1 hasta {numero} es {resultado}.")
        elif opcion == "7":
            print("Saliendo del programa...")
            break


if __name__ == "__main__":
    main()
