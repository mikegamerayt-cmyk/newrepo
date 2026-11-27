"""Configuracion del SGA leida desde variables de entorno.

Las variables secretas (usuario y clave) no tienen valor por defecto:
si faltan, el verificador lo informa en vez de usar una clave escrita en el codigo.
"""
import os

from dotenv import load_dotenv

# Lee el archivo .env si existe. No reemplaza variables que ya esten
# definidas en la terminal (override=False por defecto).
load_dotenv()

SECRETAS = ("SGA_USUARIO", "SGA_CLAVE")


class Configuracion:
    def __init__(self):
        self.usuario = os.getenv("SGA_USUARIO")
        self.clave = os.getenv("SGA_CLAVE")
        self.host = os.getenv("SGA_HOST", "localhost")
        self.puerto = int(os.getenv("SGA_PUERTO", "3306"))
        self.base_datos = os.getenv("SGA_BD", "sga_universidad")

    def variables_faltantes(self):
        """Devuelve los nombres de las variables secretas que no estan definidas."""
        return [nombre for nombre in SECRETAS if not os.getenv(nombre)]

    def datos_conexion(self):
        """Datos para mysql.connector.connect(**datos)."""
        return {
            "host": self.host,
            "port": self.puerto,
            "user": self.usuario,
            "password": self.clave,
            "database": self.base_datos,
            "use_pure": True,  # evita problemas del conector en C con PyInstaller
        }
