"""Acceso a la tabla estudiantes en MySQL."""
import mysql.connector

from modelos.estudiante import Estudiante


class RepositorioEstudiantes:
    def __init__(self, configuracion):
        self.configuracion = configuracion

    def _conectar(self):
        return mysql.connector.connect(**self.configuracion.datos_conexion())

    def registrar(self, estudiante):
        conexion = self._conectar()
        try:
            cursor = conexion.cursor()
            cursor.execute(
                "INSERT INTO estudiantes (codigo, nombre, correo) VALUES (%s, %s, %s)",
                (estudiante.codigo, estudiante.nombre, estudiante.correo),
            )
            conexion.commit()
        finally:
            conexion.close()

    def listar(self):
        conexion = self._conectar()
        try:
            cursor = conexion.cursor()
            cursor.execute("SELECT codigo, nombre, correo FROM estudiantes ORDER BY codigo")
            return [Estudiante(codigo, nombre, correo) for codigo, nombre, correo in cursor.fetchall()]
        finally:
            conexion.close()
