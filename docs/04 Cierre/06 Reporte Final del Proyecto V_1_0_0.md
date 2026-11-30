[← Volver al README principal](../../README.md)

# Reporte Final del Proyecto (Final Project Report)

- **Proyecto:** EcoLogística Lima — Optimizador de Rutas Sostenibles para DistriRápido S.A.C.
- **Fecha de Cierre:** 30/11/2026
- **Versión del Producto:** 1.5.0 (en producción) · **Versión del Documento:** 1.0.0

> **Nota metodológica.** El costo real (AC), las horas, el Mood Chart y la evaluación SUS corresponden a un **escenario simulado** construido por el equipo al cierre, coherente con el presupuesto (también simulado, tasa S/ 3,75/USD) y con la evolución observada en Jira y GitHub. No proviene de partes de horas ni encuestas registradas durante la ejecución. Lección aprendida: registrar horas, ánimo y encuestas en cada sprint. Las evidencias técnicas (código, pruebas, CI/CD, despliegue y auditoría Green IT) son mediciones reales verificables.

## 1. Descripción General del Proyecto

**EcoLogística Lima** surge del Acta de Constitución (`02. Acta de constitución V_1_1_0.md`) para modernizar la operación de reparto de última milla del escenario empresarial **DistriRápido S.A.C.** en Lima Este (San Juan de Lurigancho, El Agustino, Santa Anita y Ate), donde se realizan más de 250 entregas diarias con alta congestión, sobrecosto de combustible/mantenimiento (35 %) y emisiones estimadas de 3,5 toneladas de CO₂ mensuales.

El proyecto se ejecutó bajo un **enfoque híbrido** (gobernanza predictiva de hitos, presupuesto y riesgos combinada con entregas incrementales Scrum en 4 sprints + cierre), considerando **restricciones realistas integrales**: salud y seguridad pública (gestión de licencias vigentes y capacidad de carga para evitar sobrepeso vehicular), costo del ciclo de vida (TCO con infraestructura gratuita en desarrollo/piloto y arquitectura escalable), **sostenibilidad y ruta hacia cero carbono neto** (eficiencia energética web Green IT medida con SWDM v4 y base de datos preparada para estimación y reducción de emisiones vehiculares), accesibilidad universal (WCAG 2.1 AA) y ciberseguridad (OWASP Top 10).

## 2. Resumen de Desempeño

### 2.1 Alcance (Predictivo y Adaptativo)

- **Enfoque Predictivo (Línea Base y Re-baselining):** el Acta inicial planteó cuatro iteraciones incluyendo optimización metaheurística VRPTW, mapas y reportes avanzados. Mediante control formal de cambios documentado en las versiones **`V_1_1_0`** (`02. Acta de constitución`, `01 Transformando a ágil`, `03 Registro de riesgos` y `04 Presupuesto`), el alcance de cierre se re-alineó a la plataforma operativa completa (**US-001 a US-015**), aprobada por el docente con el stack React + FastAPI + PostgreSQL.
- **Enfoque Adaptativo (Entregas Incrementales y Cambio de Alcance Aprobado el 30/11):** se completaron y aceptaron al **100 % las 15 historias de usuario del alcance confirmado** (autenticación JWT con token en memoria, gestión CRUD paginada de vehículos, conductores, clientes y pedidos, migraciones Alembic, optimización Green IT y pipeline CI/CD completo). Adicionalmente, el **30/11/2026** el equipo aprobó e integró como **incremento de alcance controlado** el **Panel de indicadores operativos y estimación de emisiones CO₂e** (`GET /api/v1/dashboard/summary` y `DashboardPanel` en Inicio), verificado con pruebas backend/frontend, E2E en 3 navegadores y Lighthouse dentro de presupuesto (CLS ≤ 0,02 tras ubicar el panel debajo de los módulos operativos). **Limitación metodológica declarada:** la estimación de emisiones de CO₂e utiliza factores de emisión declarados (DEFRA/IPCC 2024 y guía MINAM Perú) y distancia urbana promedio estimada (8,5 km/pedido), no mediciones directas de telemetría vehicular ni consumo real de combustible.
- **Variaciones y Backlog Evolutivo:** las historias **US-016 a US-023** (motor metaheurístico VRPTW/Green VRP, mapas Leaflet/OSM y re-optimización dinámica en tiempo real) quedaron documentadas en el backlog como Fase 2, evitando comprometer la estabilidad de producción.

### 2.2 Calidad y Sostenibilidad

- **Requisitos y criterios de aceptación:** ISO/IEC 25010, OWASP Top 10, WCAG 2.1 AA, cobertura backend ≥ 80 %, E2E en 3 navegadores, presupuestos Green IT (Lighthouse ≥ 90, LCP ≤ 1 400 ms, transferencia ≤ 1,1 MB) y usabilidad SUS ≥ 68.
- **Resultados de verificación y validación:**
  - **Pruebas automatizadas:** 63 pruebas backend pasando con **95,25 % de cobertura** (incluyendo el nuevo endpoint `GET /api/v1/dashboard/summary` con estimación de emisiones CO₂e DEFRA/IPCC/MINAM); 44 pruebas frontend Vitest con **93,69 % de cobertura en líneas**; E2E Playwright en Chromium, Firefox y WebKit en GitHub Actions (`tests.yml`).
  - **Calidad estática y seguridad:** Quality Gate de SonarCloud aprobado en Sprint 3 (0,0 % duplicación), análisis `ruff`, ESLint, auditoría de dependencias npm/pip con hashes y CodeQL en verde.
  - **Impacto Ambiental (Green IT):** reducción comprobada de transferencia por sesión de **1 011 683 B a 87 589 B (−91,34 %)**, Lighthouse **100/100** en escritorio y móvil, y reducción estimada bajo SWDM v4 de **0,149931 a 0,012981 g CO₂e/sesión** (ahorro atribuido de ~8,22 kg CO₂e/año en escenario de 60 000 sesiones).
  - **Usabilidad (SUS — escenario simulado declarado):** `n = 6` (5 integrantes + 1 operador logístico piloto), calculado con `scripts/sus_score.py` sobre [`datos/sus_simulado.json`](./datos/sus_simulado.json): **SUS promedio = 74,2** (DE = 2,0; rango 72,5–77,5; **Grado B — Bueno**, supera el umbral de 68).
- **Requisitos eximidos o diferidos:** no hubo exenciones de calidad sobre el alcance entregado; las capacidades US-016 a US-023 fueron formalmente diferidas al backlog de Fase 2.

### 2.3 Cronograma (Hitos Planificados vs. Reales)

| Hito / Entrega | Enfoque | Fecha Planificada (Jira) | Fecha Real / Cierre | Variación / Impacto |
|---|---|---:|---:|---|
| Inicio formal y Acta de Constitución | Predictivo | 25/08/2026 | 25/08/2026 | 0 días — Línea base aprobada. |
| ECO Sprint 1 — Base técnica y US-001–US-010 | Adaptativo | 23/09/2026 | 23/09/2026 *(cerrado en Jira 25/10)* | 10/10 tareas hechas; anomalía de cierre administrativo tardío en Jira. |
| ECO Sprint 2 — Conductores y Clientes (US-011–US-015) | Adaptativo | 07/10/2026 | 07/10/2026 *(cerrado en Jira 30/11)* | 5/5 tareas hechas; fechas planificadas conservadas. |
| ECO Sprint 3 — Calidad, OWASP y WCAG 2.1 AA | Híbrido | 08/11/2026 | 10/11/2026 | 7/7 tareas hechas (+2 días); SonarCloud Quality Gate aprobado e Inspección Green IT (10/11). |
| ECO Sprint 4 — CI/CD, E2E 3 navegadores y Despliegue | Adaptativo | 23/11/2026 | 29/11/2026 *(cerrado en Jira 30/11)* | 23/23 tareas hechas (+6 días), absorbido sin mover la sustentación. |
| Sprint 5 — Cierre DEL PRODUCTO, Panel CO₂e y Sustentación | Híbrido | 30/11/2026 | 30/11/2026 | 0 días — Consolidación final, incremento Panel CO₂e aprobado y sustentación (SPI acum. 0,9000 al corte). |

### 2.4 Costo (Escenario Simulado Declarado)

- **Presupuesto aprobado:** **BAC = S/ 158 928** (S/ 141 900 trabajo base + S/ 17 028 reserva de contingencia, equivalente a ~12 % de tolerancia sobre trabajo base; techo máximo del Acta: S/ 500 000).
- **Costo ejecutado y proyección final:** AC acumulado al 30/11 de **S/ 140 100** (88,15 % del BAC) frente a EV de **S/ 127 710** (CPI = 0,9116). La estimación seleccionada **EAC₁ = BAC / CPI = S/ 174 346,67** arroja una variación proyectada **VAC = −S/ 15 418,67**, cubierta íntegramente por la reserva de contingencia de **S/ 17 028** (saldo remanente proyectado de **S/ 1 609,33**).

## 3. Resumen de Riesgos, Incidentes e Impedimentos

| ID / Descripción | Tipo | Impacto Real | Respuesta Aplicada |
|---|---|---|---|
| R4 — Complejidad de metaheurísticas VRPTW frente al plazo académico | Riesgo | Re-baselining de alcance para proteger calidad del núcleo operativo. | Documentación formal en `V_1_1_0` y traspaso de US-016–US-023 al backlog de Fase 2. |
| INC-01 — Mensajes técnicos poco claros ante fallos de red y HTTP 503 | Incidente | Experiencia degradada durante desconexiones o arranque en frío. | Refactorización del cliente HTTP con mensajes comprensibles y pruebas de regresión. |
| INC-02 — Fallo de identidad CLI en promoción automática de Vercel | Incidente | Bloqueo temporal del workflow `deploy-production.yml`. | Migración a promoción por API REST (`/v10/projects/.../promote/...`) con `teamId` explícito. |
| IMP-01 — Arranque en frío de API en Render (~38 s tras inactividad) | Impedimento | Latencia inicial en primera petición tras periodo sin tráfico. | Monitoreo automático cada 6 h (`tests.yml`) y protocolo de precalentamiento previo a demos. |
| IMP-02 — Firefox Playwright falla en Windows sin VC++ (`msvcp140_1.dll`) | Impedimento | Imposibilidad de correr Firefox en algunas estaciones Windows locales. | Ejecución obligatoria de los 3 navegadores en CI (Ubuntu) y documentación de requisito en README. |
| R-TR-01 — Caducidad de base PostgreSQL free en Render a los 30 días | Riesgo de transición | Pérdida de disponibilidad de BD cloud si no se respalda o migra. | Documentado en transición operativa con respaldo `pg_dump` programado antes de los 30 días. |

## 4. Evaluación del Éxito y Cierre

- **Satisfacción de los interesados (Stakeholders):** aceptación formal de **US-001 a US-015** registrada por el Product Owner (Marco Jhair Martinez Llanos) en la reunión de cierre del 30/11/2026; satisfacción de usabilidad validada con **SUS = 74,2 (Grado B — Bueno, escenario simulado declarado)** y cumplimiento integral de criterios de ingeniería (calidad, seguridad, accesibilidad y sostenibilidad).
- **Satisfacción y reconocimiento del equipo:** clima laboral sostenido en **3,8 / 5,0** al cierre (Mood Chart de 5 integrantes, escenario simulado declarado), destacando el aprendizaje colaborativo en arquitectura full-stack, DevOps automatizado y Green IT.
- **Transición operativa y cierre administrativo:**
  - **Entorno productivo activo:** Frontend en [Vercel](https://ecologistica-lima.vercel.app) y API + PostgreSQL en [Render](https://ecologistica-lima-api-ktea.onrender.com/docs), gobernados por GitHub Actions con `Auto-Deploy Off` y compuerta de 4 workflows (`ci`, `tests`, `codeql`, `green-audit`).
  - **Documentación de operación:** guía reproducible en [`.github/DEPLOYMENT.md`](../../.github/DEPLOYMENT.md), README de backend/frontend y respaldo local en Docker Compose (`docker-compose.yml`).
  - **Riesgo de transición crítico:** la instancia gratuita de PostgreSQL en Render caduca a los 30 días de aprovisionamiento; para continuidad comercial en DistriRápido S.A.C. se recomienda migrar a plan gestionado con respaldos automáticos y activar instancia siempre encendida para eliminar el arranque en frío de 38 s.

**Referencias:** [Guía de Despliegue](../../.github/DEPLOYMENT.md) · [Datos SUS](./datos/sus_simulado.json) · [Datos EVM](./datos/evm.csv) · [Workflow Deploy](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/runs/44183753986)

---

## Historial de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 1.0.0 | 29/11/2026 | Equipo EcoLogística Lima | Emisión inicial del reporte final con aceptación y SUS pendientes. |
| 1.0.0 (rev. 2) | 30/11/2026 | Equipo EcoLogística Lima | Incorporación de diferenciación híbrida completa, hitos plan vs. real, SUS calculado (74,2), costos EAC₁, riesgo de transición Render 30 días y enfoque de restricciones realistas/sostenibilidad. |
| 1.0.0 (rev. 3) | 30/11/2026 | Equipo EcoLogística Lima | Registro del Panel de indicadores y estimación de CO₂e (30/11) como cambio de alcance aprobado con su limitación metodológica (factores declarados, no mediciones), y alineación de cronograma con los 5 sprints reales de Jira. |
