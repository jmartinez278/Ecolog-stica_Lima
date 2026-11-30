[← Volver al README principal](../../README.md)

# Reporte de Variación (Variance Report)

- **Proyecto:** EcoLogística Lima — Optimizador de Rutas Sostenibles para DistriRápido S.A.C.
- **Periodo Reportado:** 18/11/2026 – 30/11/2026 (con comparación histórica Sprints 1–4)
- **Fecha de Corte:** 30/11/2026
- **Versión:** 1.0.0

> **Nota metodológica.** El costo real (AC), las horas y el Mood Chart corresponden a un **escenario simulado** construido por el equipo al cierre, coherente con el presupuesto (también simulado, tasa S/ 3,75/USD) y con la evolución observada en Jira y GitHub. No proviene de partes de horas ni encuestas registradas durante la ejecución. Lección aprendida: registrar horas y ánimo en cada sprint.

## 1. Variación de Cronograma

| Métrica / Aspecto | Detalle |
|---|---|
| **Resultados Planificados** | Completar Sprint 4 el 23/11/2026 (PV S4 = S/ 28 380) y consolidar el paquete de cierre administrativo/audiovisual al 30/11/2026 (PV cierre = S/ 14 190). PV del periodo (18–30/11): **S/ 42 570**; PV acumulado: **S/ 141 900** (100 % del presupuesto de trabajo). |
| **Resultados Reales** | Sprints 1–3 entregados a tiempo (SPI = 1,0000 en S1, S2 y S3). Sprint 4 completó sus 23 tarjetas técnicas en `Done` al 29/11/2026 (EV S4 = **S/ 28 380**). El paquete de cierre (video MP4 y consolidación final) se encuentra en ejecución el 30/11 (EV = S/ 0 bajo regla 0/100 hasta completar la entrega). EV del periodo: **S/ 28 380**; EV acumulado: **S/ 127 710**. |
| **Variación Obtenida** | **SV periodo = −S/ 14 190** (SPI periodo = **0,6667**). **SV acumulado = −S/ 14 190** (SPI acumulado = **0,9000**). Desfase de cierre de Sprint 4 de +6 días calendario, absorbido antes de la sustentación del 30/11. |
| **Causa Raíz** | (1) Integración de CI/CD en Vercel y Render con corrección de promoción vía API tras fallo de identidad de la CLI; (2) validación E2E en tres motores de navegador (incluyendo limitación local de Firefox en Windows sin VC++); (3) postergación de la producción del video MP4 y actualización de artefactos de cierre hasta estabilizar producción. |
| **Respuesta Planificada** | Aplicar congelamiento de código a las 13:00 del 30/11, completar la revisión documental y producción del video MP4 con guion cronometrado, y ejecutar el protocolo de precalentamiento de Render antes de la sustentación. |

### Comparación histórica de cronograma (Sprint 1 → Cierre, fechas Jira)

| Corte | PV acum. (S/) | EV acum. (S/) | SV acum. (S/) | SPI acum. | Estado |
|---|---:|---:|---:|---:|---|
| Sprint 1 (23/09) | 21 285 | 21 285 | 0 | 1,0000 | 🟢 Verde |
| Sprint 2 (07/10) | 63 855 | 63 855 | 0 | 1,0000 | 🟢 Verde |
| Sprint 3 (08/11) | 99 330 | 99 330 | 0 | 1,0000 | 🟢 Verde |
| Sprint 4 (23/11) | 127 710 | 127 710 | 0 | 1,0000 | 🟢 Verde |
| Cierre (30/11) | 141 900 | 127 710 | −14 190 | 0,9000 | 🟡 Ámbar |

## 2. Variación de Costo (Escenario Simulado Declarado)

| Métrica / Aspecto | Detalle |
|---|---|
| **Resultados Planificados** | Presupuesto de trabajo acumulado (PV) de **S/ 141 900** sobre un BAC total de **S/ 158 928** (incluye S/ 17 028 de reserva de contingencia; tasa S/ 3,75/USD). PV del periodo 18–30/11: **S/ 42 570**. |
| **Resultados Reales** | En el escenario simulado declarado, el AC del periodo 18–30/11 es **S/ 37 800** (Sprint 4: S/ 31 600 + Cierre: S/ 6 200) y el AC acumulado alcanza **S/ 140 100** (~1 431 horas equivalentes a tarifa mixta de S/ 97,89/h), frente a un EV acumulado de **S/ 127 710**. |
| **Variación Obtenida** | **CV periodo = −S/ 9 420** (CPI periodo = **0,7508**). **CV acumulado = −S/ 12 390** (CPI acumulado = **0,9116**). Proyección **EAC₁ = S/ 174 346,67**, con **VAC = −S/ 15 418,67** (cubierto por la reserva de contingencia de S/ 17 028, con remanente de S/ 1 609,33). |
| **Causa Raíz** | Sobreesfuerzo sostenido por complejidad técnica acumulada: curva de aprendizaje FastAPI/Docker en S1 (−S/ 1 815), retrabajo de integración y paginación en S2 (−S/ 2 730), compensado parcialmente por reutilización de componentes en S3 (+S/ 1 575), y esfuerzo adicional en S4 por CI/CD cloud, E2E multi-navegador y auditoría Green IT (−S/ 3 220), más el cierre documental en curso. |
| **Respuesta Planificada** | Mantener disciplina estricta de alcance (sin features no aprobadas en producción), controlar el cierre dentro del saldo de contingencia y adoptar registro semanal de horas reales por sprint en proyectos futuros. |

### Comparación histórica de costos (Sprint 1 → Cierre)

| Corte | PV per. (S/) | AC per. (S/) | CV per. (S/) | AC acum. (S/) | CV acum. (S/) | CPI acum. |
|---|---:|---:|---:|---:|---:|---:|
| Sprint 1 | 21 285 | 23 100 | −1 815 | 23 100 | −1 815 | 0,9214 |
| Sprint 2 | 42 570 | 45 300 | −2 730 | 68 400 | −4 545 | 0,9336 |
| Sprint 3 | 35 475 | 33 900 | +1 575 | 102 300 | −2 970 | 0,9710 |
| Sprint 4 | 28 380 | 31 600 | −3 220 | 133 900 | −6 190 | 0,9538 |
| Cierre | 14 190 | 6 200 | −6 200* | 140 100 | −12 390 | 0,9116 |

*\*En el corte de Cierre, EV del paquete = S/ 0 (regla 0/100), por lo que CV del paquete = 0 − 6 200 = −S/ 6 200.*

## 3. Variación de Calidad

| Métrica / Aspecto | Detalle |
|---|---|
| **Resultados Planificados (Métricas/Criterios)** | Cobertura de pruebas backend ≥ 80 % (SQLite y PostgreSQL), pruebas unitarias frontend, E2E en 3 navegadores, cumplimiento OWASP Top 10, WCAG 2.1 AA, presupuestos Green IT (Lighthouse ≥ 90, LCP ≤ 1 400 ms, transferencia ≤ 1,1 MB), y usabilidad SUS ≥ 68. |
| **Resultados Reales (Defectos/Pruebas)** | Backend: ≥ 59 pruebas pasando en SQLite y PostgreSQL aislado con cobertura > 90 %. Frontend: pruebas Vitest con cobertura > 93 % en líneas. SonarCloud Sprint 3: Quality Gate aprobado (0,0 % duplicación). E2E Playwright aprobado en CI en Chromium, Firefox y WebKit. Green IT: Lighthouse 100 (móvil/escritorio) y transferencia reducida a **87 589 B (−91,34 %)**. Usabilidad SUS (escenario simulado declarado, n = 6): **74,2 (Grado B — Bueno)**, superando el umbral de 68. Aceptación formal de US-001–US-015 registrada en reunión de cierre del 30/11/2026. |
| **Variación Obtenida** | **Variación positiva en calidad técnica, alcance operativo y sostenibilidad** (supera todos los umbrales de cobertura, rendimiento y eficiencia ambiental). El 30/11/2026 el equipo aprobó e integró como **cambio de alcance controlado** el **Panel de indicadores operativos y estimación de emisiones CO₂e** (`GET /api/v1/dashboard/summary`), validado con 63 pruebas backend (95,25 % cobertura), 44 pruebas Vitest (93,69 % líneas), E2E en 3 navegadores y Lighthouse dentro de presupuesto (incluyendo corrección de CLS de 0,16 a ≤ 0,02). **Limitación declarada:** la estimación de CO₂e utiliza factores de emisión declarados (DEFRA/IPCC 2024 y guía MINAM Perú) y distancia urbana estimada, no mediciones directas de telemetría ni combustible real. |
| **Causa Raíz** | El nivel gratuito de Render suspende instancias tras inactividad (arranque en frío ~38 s), y el cliente HTTP inicial exponía errores crudos del navegador. Asimismo, Firefox local en Windows requiere redistribuible VC++ (`msvcp140_1.dll`). |
| **Respuesta Planificada** | Cliente HTTP corregido con pruebas de regresión; E2E completo automatizado en GitHub Actions (Linux) con monitoreo de producción cada 6 h; precalentamiento de Render antes de demostraciones y plan de transición a instancia persistente para operación comercial. |

**Referencias:** [Datos EVM](./datos/evm.csv) · [Datos SUS simulado](./datos/sus_simulado.json) · [CI/Tests](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/runs/44182964540) · [Tablero ECO](https://jhonpaitanrcm.atlassian.net/jira/software/c/projects/ECO/boards/2/backlog)

---

## Historial de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 1.0.0 | 29/11/2026 | Equipo EcoLogística Lima | Emisión inicial del reporte de variación con AC de referencia presupuestaria. |
| 1.0.0 (rev. 2) | 30/11/2026 | Equipo EcoLogística Lima | Actualización integral con serie histórica S1–Cierre, AC simulado declarado, SUS calculado (74,2) y causas raíz vinculadas a acciones correctivas. |
| 1.0.0 (rev. 3) | 30/11/2026 | Equipo EcoLogística Lima | Alineación de fechas de cortes con Jira (S1 23/09, S2 07/10, S3 08/11, S4 23/11, Cierre 30/11) y registro formal del cambio de alcance aprobado del Panel de indicadores y estimación de CO₂e con su limitación metodológica. |
