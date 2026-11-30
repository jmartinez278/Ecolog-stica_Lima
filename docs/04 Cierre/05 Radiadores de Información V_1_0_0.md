[← Volver al README principal](../../README.md)

# Radiadores de Información (Information Radiators)

- **Proyecto:** EcoLogística Lima — Optimizador de Rutas Sostenibles para DistriRápido S.A.C.
- **Marco Ágil Utilizado:** Scrum integrado en gestión híbrida (Jira Cloud + GitHub Projects/Actions)
- **Fecha de Corte:** 30/11/2026
- **Versión:** 1.0.0

> **Nota metodológica.** El costo real (AC), las horas y el Mood Chart corresponden a un **escenario simulado** construido por el equipo al cierre, coherente con el presupuesto (también simulado, tasa S/ 3,75/USD) y con la evolución observada en Jira y GitHub. No proviene de partes de horas ni encuestas registradas durante la ejecución. Lección aprendida: registrar horas y ánimo en cada sprint.

## 1. Burndown Chart (Trabajo Restante)

![Burndown del Sprint 4](./burndown-sprint-4.png)

- **Análisis de velocidad y tasa de finalización:**
  - En el Sprint 4 (09/11 – 23/11 planificado), el lote comparable inició con 22 tarjetas, descendió a 16 actividades pendientes al 17/11 y alcanzó **0 actividades pendientes** al 29/11 (cierre efectivo en +6 días respecto a la línea ideal del 23/11).
  - **Evolución histórica en Jira (5 sprints registrados):**
    - **ECO Sprint 1 (09/09 – 23/09):** 10/10 actividades completadas (US-001 a US-010, 9 pruebas backend, 91,35 % cobertura; cerrado en Jira el 25/10).
    - **ECO Sprint 2 (23/09 – 07/10):** 5/5 actividades completadas (US-011 a US-015, 14 pruebas, 92,41 % cobertura; cerrado en Jira el 30/11 conservando fechas planificadas).
    - **ECO Sprint 3 (25/10 – 08/11):** 7/7 actividades completadas (SonarCloud, OWASP y WCAG; cerrado el 10/11).
    - **ECO Sprint 4 (09/11 – 23/11):** 23/23 actividades completadas (Green IT −91,34 %, CI/CD Vercel/Render y E2E Playwright; cerrado el 30/11).
    - **Sprint 5 — Cierre DEL PRODUCTO (17/11 – 30/11):** 10 actividades en curso al corte (sprint sin iniciar formalmente en Jira; consolidación documental y audiovisual).
  - **Observación técnica de Jira:** las tarjetas del Sprint 4 carecieron inicialmente de Story Points asignados en el tablero, generando la advertencia de estimaciones faltantes en la vista nativa de Jira; el seguimiento se respaldó en conteo de tarjetas comparables y se documentó como lección aprendida.

## 2. Burnup Chart (Trabajo Completado y Cambios de Alcance)

![Burnup del Sprint 4](./burnup-sprint-4.png)

- **Análisis de crecimiento de alcance vs. trabajo aceptado:**
  - Las actividades finalizadas crecieron de 6 (al 17/11) a 22 (al 29/11) sobre una línea de alcance estable de 22 tarjetas comparables (se excluyó ECO-54 del corte comparable por haberse incorporado fuera de la línea base inicial del 17/11).
  - A nivel de proyecto global, el re-baselining formalizó el alcance de cierre en **US-001 a US-015** (100 % completadas y aceptadas), manteniendo **US-016 a US-023** controladas en el backlog sin desestabilizar la entrega final.

## 3. Task Board / Tablero Kanban

![Tablero activo del Sprint 4](./jira-tablero-sprint-4.jpg)

- **Análisis de flujo y cuellos de botella identificados:**
  - En el corte intermedio del 17/11 se concentraron **8 tarjetas simultáneamente en la columna `QA`**, evidenciando un cuello de botella en validación manual e integración de entorno.
  - Como medida correctiva, el equipo automatizó la batería E2E en GitHub Actions (`tests.yml`) sobre PostgreSQL real y tres navegadores, drenando la cola hasta lograr **23 tarjetas en `Done` y 0 bloqueadas** al 29/11.
  - **Trazabilidad histórica de tableros:** el tablero inicial de planificación y Sprints 1–2 se conserva en [`docs/02 Planificación/images/jira/evidencia_04_tablero_scrum.png`](../02%20Planificación/images/jira/evidencia_04_tablero_scrum.png).

## 4. Mood Chart (Estado de Ánimo del Equipo — Escenario Simulado Declarado)

Escala de 1 (muy negativo) a 5 (muy positivo) para los **5 integrantes** del equipo a lo largo del proyecto:

| Integrante / Rol | Sprint 1 | Sprint 2 | Sprint 3 | Sprint Final |
|---|---:|---:|---:|---:|
| Marco Jhair Martinez Llanos — Director de Proyecto / PO | 4 | 3 | 4 | 4 |
| Jhon Robert Paitan Montes — Backend / DevOps / CI-CD | 4 | 3 | 4 | 3 |
| Luis Antony Gonzalo Guerrero — Frontend / UX | 3 | 3 | 4 | 4 |
| Rodrigo Vladimir Arce Curi — QA / E2E / Seguridad | 4 | 2 | 3 | 4 |
| Piero Pool Chaupis Leguía — Arquitectura / Datos / Green IT | 3 | 3 | 4 | 4 |
| **Promedio del equipo** | **3,6** | **2,8** | **3,8** | **3,8** |

![Mood Chart del Equipo](./mood-chart.png)

- **Interpretación del clima laboral:** el clima siguió una curva consistente con la carga técnica real del proyecto: expectativa positiva en **Sprint 1 (3,6)**; descenso en **Sprint 2 (2,8)** por la presión de integración frontend–backend, migraciones y paginación; recuperación sostenida en **Sprint 3 (3,8)** al aprobar SonarCloud y consolidar arquitectura; y cierre positivo en **Sprint Final (3,8)**, con presión localizada en DevOps (3) por la estabilización del despliegue automático Vercel/Render y satisfacción general al ver el producto en producción.

## 5. Tableros de Retrospectiva y Reunión de Cierre (30/11/2026)

![Evidencia de Retrospectiva ECO-78](./jira-eco78-retrospectiva.jpg)

- **Lo que funcionó bien:**
  - Automatización reproducible en GitHub Actions (lint, pytest SQLite/PostgreSQL, Vitest, Playwright en 3 navegadores, CodeQL y auditoría Green IT).
  - Arquitectura desacoplada (`router → service → repository` en FastAPI y carga diferida + paginación `usePagedList` en React), que facilitó lograr −91,34 % en transferencia.
  - Despliegue continuo verificado en Vercel y Render con smoke tests antes de promover producción.
- **Oportunidades de mejora:**
  - Registrar horas reales, Story Points y clima del equipo al cierre de cada sprint en lugar de reconstruirlos al final.
  - Validar compatibilidad local en Windows (ej. dependencia VC++ de Firefox) y documentar restricciones de planes gratuitos cloud (arranque en frío de 38 s y vencimiento de BD a 30 días).
  - Mantener sincronizados los estados de Jira en el mismo día en que se fusiona cada Pull Request.
- **Acciones implementadas y acuerdos de la reunión de cierre (30/11/2026):**
  - **Asistentes (5/5):** Marco Jhair Martinez Llanos, Jhon Robert Paitan Montes, Luis Antony Gonzalo Guerrero, Rodrigo Vladimir Arce Curi y Piero Pool Chaupis Leguía.
  - **Decisión de aceptación:** el Product Owner (Marco Jhair Martinez Llanos) registró la aceptación formal de las 15 historias del alcance de cierre (**US-001 a US-015**, versión 1.5.0) tras verificar CI/CD y producción.

| # | Acuerdo de mejora para continuidad / futuros proyectos | Responsable | Plazo | Evidencia |
|---|---|---|---|---|
| 1 | Mantener congelamiento de `main` a las 13:00 del 30/11 y exigir revisión de pares en todo PR futuro. | Jhon Robert Paitan Montes | 30/11/2026 (continuo) | PR en GitHub con checks en verde |
| 2 | Implementar registro semanal de horas, Story Points y Mood Chart en cada cierre de sprint. | Marco Jhair Martinez Llanos | Desde Sprint 1 de Fase 2 | Hoja de horas y tablero Jira actualizado |
| 3 | Ejecutar protocolo de respaldo PostgreSQL antes de los 30 días de vigencia del plan free de Render. | Piero Pool Chaupis Leguía | Antes del 10/12/2026 | Dump verificado y guía `.github/DEPLOYMENT.md` |

**Referencias:** [Retrospectiva Sprint 4](../03%20Inplementación/Sprint%204/02%20Retrospectiva%20del%20Sprint%20V_1_0_0.md) · [Ticket ECO-78](https://jhonpaitanrcm.atlassian.net/browse/ECO-78) · [Script de gráficos](../../scripts/cierre/graficos.py)

---

## Historial de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 1.0.0 | 29/11/2026 | Equipo EcoLogística Lima | Emisión inicial con Mood Chart vacío (3 integrantes) y acuerdos pendientes de confirmar. |
| 1.0.0 (rev. 2) | 30/11/2026 | Equipo EcoLogística Lima | Mood Chart completo (5 integrantes + gráfico PNG), acta de acuerdos de reunión de cierre del 30/11/2026, aceptación PO y trazabilidad histórica S1–S4. |
| 1.0.0 (rev. 3) | 30/11/2026 | Equipo EcoLogística Lima | Alineación de fechas y estado real de los 5 sprints de Jira (S1 23/09, S2 07/10, S3 08/11, S4 23/11, Sprint 5 Cierre 17/11–30/11). |
