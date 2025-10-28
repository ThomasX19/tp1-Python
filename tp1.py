# Trabajo Práctico N°1 — Introducción a Python con Menús
# Laboratorio de Aplicaciones II - 6°G
# Autor: Thomas Guzman

import math

def parte_a():
    while True:
        print("\n--- PARTE A: Hola Mundo y Variables ---")
        print("1. Mostrar 'Hola Python'")
        print("2. Declarar variables y mostrar tipos")
        print("3. Volver al menú principal")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            print("Hola Python")
        elif opcion == "2":
            nombre = "Thomás"
            edad = 17
            altura = 1.75
            estudiante = True
            nada = None

            print("\nVariables declaradas:")
            print(f"Nombre: {nombre} → tipo: {type(nombre)}")
            print(f"Edad: {edad} → tipo: {type(edad)}")
            print(f"Altura: {altura} → tipo: {type(altura)}")
            print(f"Estudiante: {estudiante} → tipo: {type(estudiante)}")
            print(f"Nada: {nada} → tipo: {type(nada)}")
        elif opcion == "3":
            break
        else:
            print("Opción no válida.")

def parte_b():
    while True:
        print("\n--- PARTE B: Control de Flujo ---")
        print("1. Determinar si un número es par o impar")
        print("2. Clasificar una edad")
        print("3. Volver al menú principal")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            num = int(input("Ingrese un número: "))
            if num % 2 == 0:
                print(f"El número {num} es par.")
            else:
                print(f"El número {num} es impar.")
        elif opcion == "2":
            edad = int(input("Ingrese la edad: "))
            if edad <= 11:
                print("Niño (0–11)")
            elif edad <= 17:
                print("Adolescente (12–17)")
            else:
                print("Adulto (18+)")
        elif opcion == "3":
            break
        else:
            print("Opción no válida.")

def area_circulo(radio):
    return math.pi * radio ** 2

def sumar_lista(lista):
    return sum(lista)

def parte_c():
    while True:
        print("\n--- PARTE C: Funciones ---")
        print("1. Calcular área de un círculo")
        print("2. Sumar elementos de una lista")
        print("3. Volver al menú principal")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            r = float(input("Ingrese el radio: "))
            print(f"Área del círculo: {area_circulo(r):.2f}")
        elif opcion == "2":
            numeros = input("Ingrese números separados por comas: ")
            lista = [float(x) for x in numeros.split(',')]
            print(f"Suma total: {sumar_lista(lista)}")
        elif opcion == "3":
            break
        else:
            print("Opción no válida.")

def parte_d():
    while True:
        print("\n--- PARTE D: Estructuras de Datos ---")
        print("1. Lista de lenguajes de programación")
        print("2. Diccionario de usuario")
        print("3. Volver al menú principal")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            lenguajes = ["Python", "JavaScript", "C++", "Java", "Go"]
            print("Lenguajes de programación:")
            for l in lenguajes:
                print("-", l)
        elif opcion == "2":
            usuario = {
                "nombre": "Thomás",
                "edad": 17,
                "email": "tom4s1999@gmail.com"
            }
            print("\nDatos del usuario:")
            for clave, valor in usuario.items():
                print(f"{clave}: {valor}")
        elif opcion == "3":
            break
        else:
            print("Opción no válida.")

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def saludar(self):
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años.")

def parte_e():
    while True:
        print("\n--- PARTE E: Clases y POO ---")
        print("1. Crear y saludar con una persona")
        print("2. Volver al menú principal")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            nombre = input("Ingrese nombre: ")
            edad = int(input("Ingrese edad: "))
            persona = Persona(nombre, edad)
            persona.saludar()
        elif opcion == "2":
            break
        else:
            print("Opción no válida.")

def menu_principal():
    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("A. Hola Mundo y Variables")
        print("B. Control de Flujo")
        print("C. Funciones")
        print("D. Estructuras de Datos")
        print("E. Clases y POO")
        print("S. Salir")
        opcion = input("Seleccione una opción: ").upper()

        if opcion == "A":
            parte_a()
        elif opcion == "B":
            parte_b()
        elif opcion == "C":
            parte_c()
        elif opcion == "D":
            parte_d()
        elif opcion == "E":
            parte_e()
        elif opcion == "S":
            print("¡Programa finalizado!")
            break
        else:
            print("Opción inválida, intente nuevamente.")

if __name__ == "__main__":
    menu_principal()
