[← Volver al README principal](../../README.md)

# Reporte Final del Proyecto (Final Project Report)

**Proyecto:** EcoLogística Lima · **Fecha de cierre:** 30/11/2026 · **Versión:** 1.0.0

## 1. Descripción General del Proyecto

EcoLogística Lima aborda el reparto de última milla para el escenario empresarial de DistriRápido S.A.C. El Acta contempla una plataforma de planificación sostenible. El incremento 1.5.0 entrega las capacidades operativas de gestión de vehículos, pedidos, conductores y clientes que sirven de base para la planificación posterior.

## 2. Resumen de Desempeño

### 2.1 Alcance (Predictivo y Adaptativo)

- **Predictivo:** el Acta planteó cuatro iteraciones y un alcance inicial que incluía optimización, mapas e indicadores. El cierre tiene un alcance confirmado de US-001 a US-015.
- **Adaptativo:** se implementó y verificó el incremento operativo. US-016 a US-023 permanecen en el backlog. El impacto es que la contribución a la optimización de rutas y emisiones vehiculares sigue pendiente de una implementación y medición específicas.

### 2.2 Calidad

- **Criterios y resultados:** versión 1.5.0 verificada con pruebas del backend, frontend, integración PostgreSQL y Playwright en tres navegadores. GitHub Actions registra despliegue y comprobación pública posterior.
- **Validación y requisitos eximidos:** falta evidencia de aceptación formal por historia. Las capacidades fuera del alcance se conservan en el backlog. No se localizaron exenciones individuales aprobadas.

### 2.3 Cronograma

| Hito / Entrega | Enfoque | Fecha planificada | Fecha real u observada | Variación / Impacto |
|---|---|---|---|---|
| Iteración 1 del Acta | Predictivo | 14/09/2026 | Sin fecha de aceptación localizada | La documentación histórica respalda la planificación. |
| Incremento operativo US-011 a US-015 | Adaptativo | Fin del Sprint 2, 06/10/2026 | Integración técnica documentada el 06/10 | La aceptación quedó por acreditar. |
| Iteración 3 del Acta | Predictivo | 09/11/2026 | Sin fecha equivalente de aceptación localizada | El hito original contemplaba capacidades fuera del alcance confirmado de cierre. |
| Sprint 4 | Adaptativo | 23/11/2026 | 23 tarjetas en Done observadas el 29/11 | La transición exacta y el cierre formal del sprint quedan sin fecha acreditada. |
| Cierre académico | Híbrido | 30/11/2026 | Fecha acordada 30/11. Último estado de Jira observado el 29/11. | Las tareas de cierre figuraban en curso en la última consulta. |

### 2.4 Costo

BAC de **S/ 158 928**, con **S/ 17 028** de reserva. El Acta fija un techo de S/ 500 000. No se localizó un rango de tolerancia adicional aprobado. El costo de referencia acumulado del EVM es **S/ 141 900**. Queda pendiente conciliar el costo ejecutado con horas y gastos registrados.

## 3. Resumen de Riesgos, Incidentes e Impedimentos

| ID / Descripción | Tipo | Impacto real | Respuesta aplicada |
|---|---|---|---|
| Mensajes por fallos de red y HTTP 503 | Incidente | La interfaz mostraba mensajes técnicos durante la interrupción. | Ajuste del cliente HTTP y pruebas de regresión. |
| Arranque en frío del alojamiento | Impedimento operativo | La disponibilidad inicial podía demorarse tras inactividad. | Sondeos y monitoreo público con Playwright. |
| Aceptación y cierre documental con evidencia incompleta | Riesgo | Limita la evaluación de aprobación formal y satisfacción. | Revisión de fuentes y registro de decisiones pendientes por historia. |

## 4. Evaluación del Éxito y Cierre

**Interesados.** El producto cumple la verificación técnica del alcance operativo. El SUS registraba cero respuestas al 17/11 y la aceptación formal queda por acreditar.

**Equipo.** La retrospectiva documenta aprendizajes técnicos y propuestas de mejora. La satisfacción individual y el reconocimiento acordado requieren un registro de cierre.

**Transición operativa y cierre administrativo.** El despliegue y los controles públicos están acreditados. La reunión de cierre está prevista para el 30/11. Queda por registrar su fecha efectiva, responsables operativos y decisiones de aceptación.

[Pruebas](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/runs/44182964540) · [Despliegue](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/runs/44183753986)
