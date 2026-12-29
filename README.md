# Legal Intake & Case Pipeline

> **De la consulta al contrato: dónde se pierden los clientes de una firma jurídica**
> ⚠️ **Proyecto de portafolio demostrativo.** Todos los datos son **sintéticos** (generados con `data/generate_data.py`, semilla fija). No hay clientes, pacientes, casos ni empresas reales.

![Dashboard](dashboard/legal_pipeline_dashboard.png)

## Problema de negocio
Una firma de litigios penales y de familia invierte en captación pero no sabe qué canales generan contratos reales ni cuánto cuesta la lentitud en responder. El objetivo es convertir el embudo consulta → cita → contrato en una decisión de inversión.

## Datos y origen
3.200 consultas simuladas de 2025 (`data/leads.csv`): canal, área (penal/familia), tiempo de primera respuesta, si agendó cita, si contrató, honorarios y costo del contacto. Las probabilidades de conversión por canal son **supuestos declarados** en `generate_data.py`, no estadísticas reales del sector.

## Herramientas y metodología
Python (pandas, numpy, matplotlib) para el análisis y el dashboard; SQL (sqlite) para verificar los resultados; medidas DAX para Power BI. Embudo por canal, contratación por banda de tiempo de respuesta, honorarios y costo por contrato por canal.

## Hallazgos
- Contratación global de 22,4% (717 de 3.200 consultas); el 49% agenda una cita.
- Meta Ads aporta el 36% de las consultas pero solo el 16% de los contratos (10,1% de contratación frente a 49,1% de Referido y 26,6% de Google).
- Responder en 1 hora o menos contrata 29,0%; tardar más de 4 horas, 7,6%.
- Penal concentra el 60% de los honorarios con un honorario promedio de $6,8 M frente a $3,6 M de familia.
- Costo por contrato de pauta: Meta $237 mil frente a Google $142 mil.

## Recomendaciones
1. Redirigir parte del presupuesto de Meta hacia Google y programas de referidos.
2. Fijar una meta de primera respuesta de 1 hora o menos.
3. Medir canales por costo por contrato, no por volumen de consultas.

## Límites
- Datos sintéticos: los hallazgos reflejan los supuestos del generador, no el mercado real; el objetivo es demostrar el método.
- La relación velocidad–contratación es una asociación; validar con un experimento.

## Estructura
```
data/        generador y dataset sintético
analysis/    analysis.py + tablas resultado
sql/         consultas de verificación
powerbi/     medidas DAX
dashboard/   build_dashboard.py + style.py + PNG
```

## Cómo reproducirlo
```bash
pip install -r requirements.txt
python data/generate_data.py
python analysis/analysis.py
python dashboard/build_dashboard.py
```
El análisis incluye una verificación cruzada (pandas contra SQL) y medidas DAX listas para Power BI en `powerbi/`.

*Autora: Valentina Castelar Saavedra · [LinkedIn](https://www.linkedin.com/in/valecastelarsaavedra/)*
