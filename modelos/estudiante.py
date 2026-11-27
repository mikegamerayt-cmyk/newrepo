"""Modelo de estudiante del SGA."""


class Estudiante:
    def __init__(self, codigo, nombre, correo):
        self.codigo = codigo.strip()
        self.nombre = nombre.strip()
        self.correo = correo.strip()

    def es_valido(self):
        """Revisa que no haya campos vacios y que el correo tenga @."""
        return bool(self.codigo and self.nombre and "@" in self.correo)

    def __str__(self):
        return f"{self.codigo} | {self.nombre} | {self.correo}"
