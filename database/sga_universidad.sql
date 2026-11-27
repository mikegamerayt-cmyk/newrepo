-- sga_universidad.sql | Crea la base y las tablas de la prueba de concepto del SGA.
-- Se puede ejecutar varias veces sin error. No crea usuarios ni guarda claves:
-- el usuario sga_app se crea aparte (ver README).

CREATE DATABASE IF NOT EXISTS sga_universidad
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_general_ci;

USE sga_universidad;

CREATE TABLE IF NOT EXISTS estudiantes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    codigo VARCHAR(20) NOT NULL UNIQUE,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(100) NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS cursos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    codigo VARCHAR(20) NOT NULL UNIQUE,
    nombre VARCHAR(100) NOT NULL,
    creditos INT NOT NULL
);
