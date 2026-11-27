"""verificar_entorno.py | Comprueba que el SGA puede ejecutarse en este equipo.

Uso:  python verificar_entorno.py
Codigo de salida: 0 = todo listo, 1 = algo falla.
Asi otro programa puede decidir sin leer el texto:
    python verificar_entorno.py && python main.py
"""
import importlib
import sys
from pathlib import Path

PYTHON_MINIMO = (3, 10)
PAQUETES = {"mysql.connector": "mysql-connector-python", "dotenv": "python-dotenv"}
ARCHIVOS = ("README.md", "requirements.txt", ".env.example", "database/sga_universidad.sql")
CARPETA = Path(__file__).resolve().parent

# Numero de error de MySQL -> (causa, que hacer). No se muestra el mensaje
# original porque puede traer el usuario y el servidor.
CAUSAS = {
    1045: ("usuario o clave incorrectos", "revise SGA_USUARIO y SGA_CLAVE"),
    1044: ("el usuario no tiene permiso sobre la base", "ejecute el GRANT del README"),
    1049: ("la base de datos no existe", "ejecute database/sga_universidad.sql en Workbench"),
    2003: ("el servidor MySQL no responde", "inicie el servicio MySQL84 o revise SGA_HOST y SGA_PUERTO"),
    2005: ("no se encontro el servidor", "revise SGA_HOST"),
}


class Resultado:
    def __init__(self, nombre, ok, detalle, solucion=""):
        self.nombre = nombre
        self.ok = ok
        self.detalle = detalle
        self.solucion = solucion

    def __str__(self):
        texto = f"[{'OK' if self.ok else 'FALLA'}] {self.nombre}: {self.detalle}"
        if not self.ok and self.solucion:
            texto += f"\n        -> {self.solucion}"
        return texto


class VerificadorEntorno:
    def __init__(self):
        self.configuracion = None

    def revisar_python(self):
        version = ".".join(str(n) for n in sys.version_info[:3])
        if sys.version_info >= PYTHON_MINIMO:
            return Resultado("Python", True, version)
        minimo = ".".join(str(n) for n in PYTHON_MINIMO)
        return Resultado("Python", False, f"{version}, se necesita {minimo} o superior",
                         "instale una version mas reciente desde python.org")

    def revisar_paquetes(self):
        faltan = []
        for modulo, paquete in PAQUETES.items():
            try:
                importlib.import_module(modulo)
            except ImportError:
                faltan.append(paquete)
        if faltan:
            return Resultado("Paquetes", False, "faltan: " + ", ".join(faltan),
                             "active el entorno virtual y ejecute pip install -r requirements.txt")
        from servicios.configuracion import Configuracion
        self.configuracion = Configuracion()
        return Resultado("Paquetes", True, "instalados")

    def revisar_archivos(self):
        faltan = [archivo for archivo in ARCHIVOS if not (CARPETA / archivo).exists()]
        if faltan:
            return Resultado("Archivos del proyecto", False, "faltan: " + ", ".join(faltan),
                             "descargue de nuevo la Release v1.0.0")
        return Resultado("Archivos del proyecto", True, "completos")

    def revisar_variables(self):
        if self.configuracion is None:
            return Resultado("Variables de entorno", False, "no se revisaron",
                             "primero instale los paquetes")
        faltan = self.configuracion.variables_faltantes()   # SGA_USUARIO, SGA_CLAVE
        if not faltan:
            return Resultado("Variables de entorno", True, "definidas")
        return Resultado("Variables de entorno", False, "faltan: " + ", ".join(faltan),
                         "definalas en la terminal o copie .env.example como .env")

    def revisar_base_datos(self):
        if self.configuracion is None or self.configuracion.variables_faltantes():
            return Resultado("MySQL", False, "no se probo la conexion",
                             "primero corrija las lineas anteriores")
        import mysql.connector
        try:
            conexion = mysql.connector.connect(connection_timeout=5,
                                               **self.configuracion.datos_conexion())
        except mysql.connector.Error as error:
            # NO se imprime el mensaje: puede traer el usuario y el servidor
            detalle, solucion = CAUSAS.get(error.errno,
                                           (f"no se pudo conectar (error {error.errno})",
                                            "revise que MySQL este instalado y encendido"))
            return Resultado("MySQL", False, detalle, solucion)
        conexion.close()
        return Resultado("MySQL", True, f"conectado a {self.configuracion.base_datos}")

    def ejecutar(self):
        return [self.revisar_python(), self.revisar_paquetes(), self.revisar_archivos(),
                self.revisar_variables(), self.revisar_base_datos()]


def main():
    print("Verificador de entorno del SGA - Grupo 6\n")
    resultados = VerificadorEntorno().ejecutar()
    for resultado in resultados:
        print(resultado)
    if all(resultado.ok for resultado in resultados):
        print("\nTodo listo. Ya puede ejecutar: python main.py")
        return 0
    print("\nCorrija las lineas en FALLA y vuelva a ejecutar este verificador.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
