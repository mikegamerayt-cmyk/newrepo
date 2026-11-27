"""SGA - prueba de concepto de despliegue (Grupo 6).

Menu de consola minimo: registrar y listar estudiantes en MySQL.
Antes de ejecutarlo, corra verificar_entorno.py.
"""
import mysql.connector

from modelos.estudiante import Estudiante
from servicios.configuracion import Configuracion
from servicios.repositorio_estudiantes import RepositorioEstudiantes


def registrar(repositorio):
    codigo = input("Codigo: ")
    nombre = input("Nombre: ")
    correo = input("Correo: ")
    estudiante = Estudiante(codigo, nombre, correo)
    if not estudiante.es_valido():
        print("Datos incompletos o correo sin @. No se registro.")
        return
    try:
        repositorio.registrar(estudiante)
        print("Estudiante registrado.")
    except mysql.connector.IntegrityError:
        print("Ya existe un estudiante con ese codigo.")


def listar(repositorio):
    estudiantes = repositorio.listar()
    if not estudiantes:
        print("No hay estudiantes registrados.")
        return
    for estudiante in estudiantes:
        print(estudiante)


def main():
    configuracion = Configuracion()
    if configuracion.variables_faltantes():
        print("Faltan variables de entorno. Ejecute primero: python verificar_entorno.py")
        return
    repositorio = RepositorioEstudiantes(configuracion)

    while True:
        print("\n--- SGA (prueba de concepto) ---")
        print("1. Registrar estudiante")
        print("2. Listar estudiantes")
        print("3. Salir")
        opcion = input("Opcion: ").strip()
        try:
            if opcion == "1":
                registrar(repositorio)
            elif opcion == "2":
                listar(repositorio)
            elif opcion == "3":
                print("Hasta luego.")
                break
            else:
                print("Opcion no valida.")
        except mysql.connector.Error as error:
            print(f"No se pudo conectar a MySQL (error {error.errno}). Ejecute verificar_entorno.py")


if __name__ == "__main__":
    main()
