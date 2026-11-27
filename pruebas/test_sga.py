"""Pruebas del SGA que no necesitan MySQL. Ejecutar con: python -m pytest"""
from modelos.estudiante import Estudiante
from servicios.configuracion import Configuracion
from verificar_entorno import VerificadorEntorno


def test_secretos_sin_valor_por_defecto(monkeypatch):
    monkeypatch.delenv("SGA_USUARIO", raising=False)
    monkeypatch.delenv("SGA_CLAVE", raising=False)
    configuracion = Configuracion()
    assert configuracion.usuario is None
    assert configuracion.clave is None
    assert configuracion.variables_faltantes() == ["SGA_USUARIO", "SGA_CLAVE"]


def test_valores_por_defecto_no_secretos(monkeypatch):
    for nombre in ("SGA_HOST", "SGA_PUERTO", "SGA_BD"):
        monkeypatch.delenv(nombre, raising=False)
    datos = Configuracion().datos_conexion()
    assert datos["host"] == "localhost"
    assert datos["port"] == 3306
    assert datos["database"] == "sga_universidad"


def test_variables_definidas(monkeypatch):
    monkeypatch.setenv("SGA_USUARIO", "sga_app")
    monkeypatch.setenv("SGA_CLAVE", "prueba")
    assert Configuracion().variables_faltantes() == []


def test_verificador_detecta_variables_faltantes(monkeypatch):
    monkeypatch.delenv("SGA_USUARIO", raising=False)
    monkeypatch.delenv("SGA_CLAVE", raising=False)
    verificador = VerificadorEntorno()
    verificador.revisar_paquetes()
    resultado = verificador.revisar_variables()
    assert not resultado.ok
    assert "SGA_USUARIO" in resultado.detalle


def test_verificador_no_conecta_sin_variables(monkeypatch):
    monkeypatch.delenv("SGA_USUARIO", raising=False)
    monkeypatch.delenv("SGA_CLAVE", raising=False)
    verificador = VerificadorEntorno()
    verificador.revisar_paquetes()
    assert not verificador.revisar_base_datos().ok


def test_estudiante_valido_e_invalido():
    assert Estudiante("2026001", "Ana Gomez", "ana@unilibre.edu.co").es_valido()
    assert not Estudiante("", "Ana Gomez", "ana@unilibre.edu.co").es_valido()
    assert not Estudiante("2026002", "Luis Rojas", "correo-sin-arroba").es_valido()
