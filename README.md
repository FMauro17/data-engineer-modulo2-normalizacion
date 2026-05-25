# Laboratorio Adicional - Módulo 2: Normalización de Tabla de Proveedores

## Descripción
Ejercicio del laboratorio adicional del Módulo 2 del curso de Data Engineering
en EducacionIT. Se implementó el proceso completo de normalización de una tabla
de proveedores aplicando las formas normales 1FN, 2FN y 3FN usando DataFrames
de pandas.

## Problema inicial
La tabla original de proveedores contenía el campo `provincia` con valores
no atómicos como "Buenos Aires / Argentina", mezclando provincia y país
en una sola celda. Esto viola la Primera Forma Normal (1FN).

## Proceso de normalización
- **1FN:** Se separó el campo provincia en dos atributos: provincia y país.
- **2FN:** Se verificó que no existan dependencias parciales respecto a la clave primaria.
- **3FN:** Se eliminaron las dependencias transitivas separando la información geográfica en tablas independientes.

## Tablas resultantes
1. **País** - id_pais, nombre_pais
2. **Provincia** - id_provincia, nombre_provincia, id_pais (FK)
3. **Departamento** - id_departamento, nombre_departamento, id_provincia (FK)
4. **Ciudad** - id_ciudad, nombre_ciudad, id_departamento (FK)
5. **Dirección** - id_direccion, direccion, id_ciudad (FK)
6. **Proveedor** - id_proveedor, nombre_proveedor, id_direccion (FK)

## Tecnologías utilizadas
- Python 3.13
- Pandas - para la creación de los DataFrames

## Autor
Mauro Filani - Curso Data Engineering - EducacionIT - Mayo 2026