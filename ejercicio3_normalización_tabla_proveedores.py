'''
Ejercicio 3: Normalización de la tabla de
proveedores
Consignas
1. Tabla original. La tabla inicial contiene los
siguientes atributos:
● id_proveedor
● nombre_proveedor
● direccion
● ciudad
● departamento
● provincia
Problema detectado:
El campo provincia contiene valores no
atómicos, por ejemplo: Buenos Aires /
Argentina.

2. Primera Forma Normal (1FN).
Condición:
Cada atributo debe contener valores atómicos
(sin múltiples valores en un mismo campo).
Acción:
Separar el campo provincia en dos atributos.
Resultado:
● id_proveedor
● nombre_proveedor
● direccion
● ciudad
● departamento
● provincia
● pais

3. Identificación de dependencias funcionales.
Dependencias observadas:
● id_proveedor → nombre_proveedor
● id_proveedor → direccion
Sin embargo:
● direccion → ciudad
● ciudad → departamento
● departamento → provincia
● provincia → pais
Conclusión:
Existen dependencias transitivas
(problema de 3FN).

4. Segunda Forma Normal (2FN).
Condición:
No debe haber dependencias parciales
respecto de la clave primaria.
En este caso:
● La clave primaria es simple
(id_proveedor).
● No hay dependencias parciales.
Resultado:
La tabla cumple 2FN.

5. Tercera Forma Normal (3FN).
Condición:
No debe haber dependencias transitivas.
Problema:
La información geográfica no depende
directamente del proveedor.
Acción:
Separar las entidades.

6. Modelo normalizado (tablas resultantes).
Tabla: Proveedor
● id_proveedor (PK)
● nombre_proveedor
● id_ubicacion (FK)
Tabla: Ubicacion
● id_ubicacion (PK)
● direccion
● id_ciudad (FK)
Tabla: Ciudad
● id_ciudad (PK)
● nombre_ciudad
● id_departamento (FK)
Tabla: Departamento
● id_departamento (PK)
● nombre_departamento
● id_provincia (FK)

Tabla: Provincia
● id_provincia (PK)
● nombre_provincia
● id_pais (FK)
Tabla: Pais
● id_pais (PK)
● nombre_pais

7. Relaciones entre tablas:
● Proveedor.id_ubicacion →
Ubicacion.id_ubicacion
● Ubicacion.id_ciudad → Ciudad.id_ciudad
● Ciudad.id_departamento →
Departamento.id_departamento
● Departamento.id_provincia →
Provincia.id_provincia
● Provincia.id_pais → Pais.id_pais

8. Proceso de carga de datos. Orden
recomendado:
1. País
2. Provincia
3. Departamento
4. Ciudad
5. Ubicación
6. Proveedor
Objetivo:
● Evitar duplicación de datos.
● Garantizar integridad referencial.

9. Validación y limpieza de datos. Problemas
detectados en el dataset:
Inconsistencias ortográficas:
○ “Avellandea” → “Avellaneda”
○ “Coronel Bransen” → “Coronel Brandsen”
Inconsistencias de acentos:
○ “Cordoba” → “Córdoba”
○ “Tucuman” → “Tucumán”
Recomendación:
Normalizar y estandarizar valores antes
de la carga.

10. Resultado conceptual.
Antes (tabla desnormalizada):
id_proveedor | nombre | direccion |
ciudad | departamento | provincia 1 |
Educ IT SA | BEREGUESTEIN 36 |
Avellaneda | Avellaneda | Buenos Aires
/ Argentina
Después (modelo normalizado):
Proveedor
1 | Educ IT SA | 15
Ubicacion
15 | BEREGUESTEIN 36 | 8
Ciudad
8 | Avellaneda | 3
''' 



"""
Ejercicio 3 - Normalización de tabla de proveedores
Autor: Mauro Filani
Fecha: Mayo 2026
Descripción: Implementación del modelo normalizado de una tabla
             de proveedores aplicando 1FN, 2FN y 3FN usando
             DataFrames de pandas.
"""

# IMPORTAMOS PANDAS:
import pandas as pd

# ============================================================
# TABLA 1: PAIS
# Es la tabla más independiente, no depende de ninguna otra.
# ============================================================
df_pais = pd.DataFrame([
    {"id_pais": 1, "nombre_pais": "Argentina"}
])

print("TABLA PAIS:")
print(df_pais.to_string(index=False))
print() 

# ============================================================
# TABLA 2: PROVINCIA
# Depende de Pais. Usa id_pais como clave foránea (FK).
# ============================================================
df_provincia = pd.DataFrame([
    {"id_provincia": 1, "nombre_provincia": "Buenos Aires", "id_pais": 1},
    {"id_provincia": 2, "nombre_provincia": "Córdoba", "id_pais": 1},
    {"id_provincia": 3, "nombre_provincia": "Tucumán", "id_pais": 1}
])

print("TABLA PROVINCIA:")
print(df_provincia.to_string(index=False))
print()

# ============================================================
# TABLA 3: DEPARTAMENTO
# Depende de Provincia. Usa id_provincia como clave foránea (FK).
# ============================================================
df_departamento = pd.DataFrame([
    {"id_departamento": 1, "nombre_departamento": "Avellaneda", "id_provincia": 1},
    {"id_departamento": 2, "nombre_departamento": "Córdoba", "id_provincia": 2},
    {"id_departamento": 3, "nombre_departamento": "Tucumán", "id_provincia": 3}
]) 

print("TABLA DEPARTAMENTO:")
print(df_departamento.to_string(index=False))
print()

# ============================================================
# TABLA 4: CIUDAD
# Depende de Departamento. Usa id_departamento como FK.
# ============================================================
df_ciudad = pd.DataFrame([
    {"id_ciudad": 1, "nombre_ciudad": "Avellaneda", "id_departamento": 1},
    {"id_ciudad": 2, "nombre_ciudad": "Córdoba", "id_departamento": 2},
    {"id_ciudad": 3, "nombre_ciudad": "Tucumán", "id_departamento": 3}
]) 
print("TABLA CIUDAD:")
print(df_ciudad.to_string(index=False))
print() 

# ============================================================
# TABLA 5: DIRECCION
# Depende de Ciudad. Usa id_ciudad como clave foránea (FK).
# ============================================================
df_direccion = pd.DataFrame([
    {"id_direccion": 1, "direccion": "BEREGUESTEIN 36", "id_ciudad": 1},
    {"id_direccion": 2, "direccion": "AV. CORRIENTES 123", "id_ciudad": 2},
    {"id_direccion": 3, "direccion": "SAN MARTIN 456", "id_ciudad": 3}
])
print("TABLA DIRECCION:")
print(df_direccion.to_string(index=False))
print() 

# ============================================================
# TABLA 6: PROVEEDOR
# Tabla principal. Usa id_direccion como clave foránea (FK).
# ============================================================
df_proveedor = pd.DataFrame([
    {"id_proveedor": 1, "nombre_proveedor": "Educ IT SA", "id_direccion": 1},
    {"id_proveedor": 2, "nombre_proveedor": "Proveedor B", "id_direccion": 2},
    {"id_proveedor": 3, "nombre_proveedor": "Proveedor C", "id_direccion": 3}
])
print("TABLA PROVEEDOR:")
print(df_proveedor.to_string(index=False))
print() 