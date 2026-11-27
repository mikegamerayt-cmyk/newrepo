# SGA – Prueba de concepto de despliegue (Grupo 6)

Proyecto mínimo para mostrar cómo se instala y se verifica el Sistema de Gestión Académica (SGA) en un equipo distinto al de desarrollo. Es una aplicación de consola en Python que guarda estudiantes en MySQL.

Programación I (POO con Python), Universidad Libre – Seccional Pereira.

## Requisitos

| Programa | Versión | Descarga |
| --- | --- | --- |
| Python | 3.10 a 3.14 | https://www.python.org/downloads/ (marcar «Add python.exe to PATH») |
| MySQL Server | 8.0 o superior | https://dev.mysql.com/downloads/mysql/ |
| MySQL Workbench | la más reciente | https://dev.mysql.com/downloads/workbench/ |
| Git | cualquiera | https://git-scm.com/downloads |

## Instalación paso a paso

Los comandos son para **CMD** de Windows. Al final hay una tabla con los de PowerShell y Linux/macOS.

### 1. Descargar el proyecto

```
git clone --branch v1.0.0 https://github.com/<usuario>/sga-grupo6.git
cd sga-grupo6
```

O descargar el ZIP de la Release v1.0.0, descomprimirlo y abrir CMD dentro de la carpeta.

### 2. Crear y activar el entorno virtual

```
python -m venv .venv
.venv\Scripts\activate
```

Debe aparecer `(.venv)` al inicio de la línea.

### 3. Instalar las dependencias

```
pip install -r requirements.txt
```

### 4. Crear la base de datos

1. Abrir MySQL Workbench y conectarse a la instancia local con el usuario `root`.
2. File → Open SQL Script → `database/sga_universidad.sql` → botón del rayo.
3. En una pestaña nueva, crear el usuario del SGA (cambiar `su_clave` por una clave propia):

```sql
CREATE USER IF NOT EXISTS 'sga_app'@'localhost' IDENTIFIED BY 'su_clave';
GRANT SELECT, INSERT, UPDATE, DELETE ON sga_universidad.* TO 'sga_app'@'localhost';
```

El SGA nunca se conecta con `root`: `sga_app` solo puede leer y modificar datos de `sga_universidad`.

### 5. Definir las variables de entorno

```
set SGA_USUARIO=sga_app
set SGA_CLAVE=su_clave
```

Sin espacios alrededor del `=`. Solo duran mientras esa ventana esté abierta.

Para no escribirlas cada vez: copiar `.env.example` como `.env` y llenar los valores. El archivo `.env` está en `.gitignore` y nunca se sube a GitHub.

### 6. Verificar el entorno

```
python verificar_entorno.py
```

Todas las líneas deben decir `[OK]`. Si alguna dice `[FALLA]`, debajo aparece qué hacer. El programa termina con código 0 si todo está listo y 1 si algo falla (`echo %errorlevel%`).

### 7. Ejecutar el SGA

```
python main.py
```

## Variables de entorno

| Variable | Para qué sirve | ¿Secreta? | Valor por defecto |
| --- | --- | --- | --- |
| `SGA_USUARIO` | Usuario de MySQL | Sí | ninguno (obligatoria) |
| `SGA_CLAVE` | Clave de ese usuario | Sí | ninguno (obligatoria) |
| `SGA_HOST` | Servidor de MySQL | No | `localhost` |
| `SGA_PUERTO` | Puerto de MySQL | No | `3306` |
| `SGA_BD` | Nombre de la base | No | `sga_universidad` |

## Comandos en otras terminales

| Acción | PowerShell | Linux / macOS |
| --- | --- | --- |
| Activar el entorno | `.venv\Scripts\Activate.ps1` | `source .venv/bin/activate` |
| Definir una variable | `$env:SGA_USUARIO="sga_app"` | `export SGA_USUARIO=sga_app` |
| Ver el código de salida | `echo $LASTEXITCODE` | `echo $?` |

Si PowerShell no deja ejecutar `Activate.ps1`: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`.

## Pruebas

```
python -m pytest
```

Las pruebas no necesitan MySQL.

## Problemas frecuentes

| Síntoma | Causa | Solución |
| --- | --- | --- |
| `'python' no se reconoce como un comando` | Python no está en el PATH | Reinstalar marcando «Add python.exe to PATH», o usar `py` |
| `No module named 'mysql'` | El entorno virtual no está activo | `.venv\Scripts\activate` |
| [FALLA] Variables de entorno | No se definieron o se definieron en otra ventana | Repetir el paso 5 en la misma ventana |
| [FALLA] MySQL: usuario o clave incorrectos (1045) | Clave mal escrita o usuario no creado | Revisar el paso 4 y el paso 5 |
| [FALLA] MySQL: la base de datos no existe (1049) | No se ejecutó el script SQL | Paso 4 |
| [FALLA] MySQL: el servidor no responde (2003) | MySQL está apagado | Servicios de Windows → MySQL → Iniciar |

## Estructura

```
sga-grupo6/
├── main.py                  menú de consola
├── verificar_entorno.py     revisa Python, paquetes, archivos, variables y MySQL
├── requirements.txt         dependencias con versión exacta
├── .env.example             nombres de las variables (sin secretos)
├── .gitignore
├── pytest.ini
├── database/
│   └── sga_universidad.sql  crea la base y las tablas
├── modelos/
│   └── estudiante.py
├── servicios/
│   ├── configuracion.py     lee las variables de entorno
│   └── repositorio_estudiantes.py
└── pruebas/
    └── test_sga.py
```
