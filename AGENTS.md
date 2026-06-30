# AGENTS.md

## Proyecto

Este repositorio se llama Agro-Monitor Perú.

El objetivo es construir un proyecto de análisis de datos agrícolas del Perú usando Python, SQL Server y Power BI.

## Fuentes de datos

Las fuentes principales serán:

- INEI
- MIDAGRI
- SISAP
- BCRP
- SENAMHI

## Reglas principales

- No inventar datos.
- No mezclar datos reales con datos ficticios sin indicarlo.
- Toda fuente usada debe registrarse en `docs/fuentes_datos.md`.
- Separar extracción, transformación, carga y análisis.
- Los datos originales deben guardarse en `data/raw`.
- Los datos limpios deben guardarse en `data/processed`.
- Los datos finales para Power BI deben guardarse en `data/final`.
- Mantener funciones pequeñas, claras y reutilizables.
- Documentar decisiones técnicas en `docs/decisiones_tecnicas.md`.

## Stack

- Python
- Pandas
- NumPy
- SQL Server
- Power BI
- Jupyter Notebook

## Comandos

Instalar dependencias:

pip install -r requirements.txt

Ejecutar pruebas:

python -m pytest

## Convenciones

- Usar nombres de archivos en minúsculas.
- Usar snake_case en Python.
- Usar nombres claros para columnas.
- Normalizar fechas, regiones y productos antes de cargar datos a SQL Server.
- Evitar subir datos pesados o sensibles al repositorio.