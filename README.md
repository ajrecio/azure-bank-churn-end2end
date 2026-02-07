# azure-bank-churn-end2end

Proyecto **end-to-end de datos en Azure** para el análisis y priorización del abandono de clientes (churn) en el sector bancario.

El foco no está en un modelo aislado ni en un dashboard, sino en **diseñar una plataforma de datos reproducible, auditable y alineada con negocio**, separando claramente **ingeniería de datos, analítica y machine learning**.

---

## 🧠 Problema de negocio

En banca, el churn implica:
- pérdida directa de ingresos,
- aumento del coste de captación,
- mala asignación de recursos comerciales.

Este proyecto responde a preguntas clave:
- ¿Qué segmentos concentran mayor abandono?
- ¿Dónde se pierde más saldo?
- ¿Cómo priorizar segmentos y clientes por **riesgo e impacto**?

---

## 🏗️ Arquitectura general

Arquitectura **híbrida y realista**, diseñada para evitar fugas de información y retrabajo:

### Pipeline A – Data Science & ML (local)
- Preparación del dataset para modelado
- Entrenamiento y validación de modelos de churn
- Generación de probabilidades de abandono
- Exportación de artefactos (modelo + scoring)

### Pipeline B – Plataforma Big Data (Azure)
- Azure Data Lake Gen2 (RAW / CURATED / ANALYTICS)
- Azure Data Factory (orquestación)
- Azure SQL Database (Data Warehouse)
- Power BI (explotación y reporting)

El ML **no entrena en cloud**: solo se integra el *scoring* final.  
Esto evita leakage, dependencias artificiales y pipelines irreales.

---

## 🧱 Data Engineering (lo importante del proyecto)

Este proyecto **no usa** enfoques frágiles tipo `TRUNCATE + LOAD`.

Se implementan patrones profesionales:

- Ingesta **incremental e idempotente**
- Registro de ficheros cargados (file registry)
- Watermarks por pipeline
- Stored Procedures para lógica crítica
- Separación clara de responsabilidades:
  - ADF orquesta
  - SQL ejecuta la lógica

### Capas de datos
- **RAW**: datos originales versionados
- **STAGING**: aterrizaje con trazabilidad
- **CURATED**: limpieza y deduplicación incremental
- **DW**: modelo estrella
- **KPI layer**: métricas de negocio calculadas en SQL

---

## ⭐ Modelo de datos

Se construye un **esquema estrella** con grano cerrado:

- **fact_customer_churn_snapshot**
  - 1 fila por cliente
- Dimensiones:
  - geografía
  - actividad
  - número de productos
  - cliente
  - etc.

El modelo está pensado para:
- consultas eficientes,
- KPIs coherentes,
- Power BI sin lógica de negocio en DAX.

---

## 📊 KPIs y analítica

Entre otros indicadores:

- Churn global
- Churn por país, edad, actividad y nº de productos
- Saldo en riesgo (proxy)
- **Driver Matrix** para priorizar segmentos por:
  - churn rate
  - impacto económico
  - tamaño del segmento

Todos los KPIs se calculan **en SQL**, no en Power BI.

---

## 🧰 Stack tecnológico

- Azure Data Lake Storage Gen2
- Azure Data Factory
- Azure SQL Database
- Power BI
- SQL (Stored Procedures)
- Python (Pipeline A – ML)

---

## 📁 Estructura del repositorio

- arm_template/ -> ARM templates de Azure Data Factory
- sql/ -> Esquemas, tablas y stored procedures
- powerbi/ -> Dashboard Power BI (.pbix)

---

## 🎯 Qué demuestra este proyecto

- Diseño de arquitectura de datos end-to-end
- Ingeniería de pipelines robustos y reproducibles
- Separación clara entre ETL, analítica y ML
- Enfoque orientado a negocio, no solo a métricas técnicas

Este proyecto está pensado como **portfolio profesional**, no como ejercicio académico aislado.

---

## 👥 Contributors

- Antonio Jiménez – Data Engineering & Architecture  
- Otros colaboradores (ver CONTRIBUTORS.md)


