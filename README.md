# Agro-Monitor Perú

Agro-Monitor Perú es un proyecto de análisis de datos enfocado en la producción, precios y abastecimiento de productos agrícolas estratégicos del Perú.

## Objetivo

Integrar datos oficiales de INEI, MIDAGRI, SISAP, BCRP y SENAMHI para construir un dashboard en Power BI que permita analizar el comportamiento de productos agrícolas como papa, arroz, maíz, café, palta, pollo, limón, cebolla y tomate.

## Alcance inicial

El proyecto tendrá una primera versión descriptiva y una segunda versión predictiva.

### Versión descriptiva

- Producción agrícola por región.
- Precios mayoristas por producto.
- Abastecimiento en mercados mayoristas.
- Variaciones mensuales y anuales.
- Alertas por subidas anormales de precios.
- Comparación entre precio y volumen ingresado.

### Versión predictiva

- Predicción básica de precios mensuales.
- Identificación de productos con posible incremento de precio.
- Análisis de tendencia y estacionalidad.

## Stack tecnológico

- Python
- Pandas
- SQL Server
- Power BI
- Jupyter Notebook
- GitHub
- Codex OpenAI

## Productos iniciales

- Papa
- Arroz
- Maíz
- Café
- Palta
- Pollo
- Limón
- Cebolla
- Tomate

## Estructura del proyecto

- `data/raw`: datos originales descargados.
- `data/processed`: datos limpios.
- `data/final`: archivos listos para Power BI o SQL Server.
- `notebooks`: análisis exploratorio y predicción.
- `src`: scripts de extracción, limpieza, carga y análisis.
- `sql`: scripts para base de datos.
- `powerbi`: dashboard final.
- `docs`: documentación del proyecto.