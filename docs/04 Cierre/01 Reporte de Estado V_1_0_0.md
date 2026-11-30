[← Volver al README principal](../../README.md)

# Reporte de Estado del Proyecto (Status Report)

- **Proyecto:** EcoLogística Lima — Optimizador de Rutas Sostenibles para DistriRápido S.A.C.
- **Fecha de Corte:** 30/11/2026
- **Periodo Reportado:** 18/11/2026 – 30/11/2026 (Sprint 4 y Cierre)
- **Versión:** 1.0.0

> **Nota metodológica.** El costo real (AC), las horas y el Mood Chart corresponden a un **escenario simulado** construido por el equipo al cierre, coherente con el presupuesto (también simulado, tasa S/ 3,75/USD) y con la evolución observada en Jira y GitHub. No proviene de partes de horas ni encuestas registradas durante la ejecución. Lección aprendida: registrar horas y ánimo en cada sprint. Las métricas técnicas (pruebas, CI/CD, despliegue y auditoría Green IT) son mediciones reales verificables.

## 1. Información de Alcance

- **Logros completados:**
  - Entrega y verificación de la plataforma operativa (**v1.5.0**) que cubre **US-001 a US-015** (autenticación JWT, gestión de vehículos, pedidos, conductores y clientes con paginación eficiente), enriquecida al cierre con el **Panel de Indicadores Operativos y Estimación de Emisiones CO₂e** (`GET /api/v1/dashboard/summary`, factores DEFRA/IPCC 2024 y guía MINAM Perú).
  - Despliegue continuo operativo en Vercel (frontend) y Render (FastAPI + PostgreSQL), gobernado por GitHub Actions (`ci.yml`, `tests.yml`, `deploy-production.yml`, `codeql.yml`, `green-audit.yml`).
  - Optimización Green IT verificada: reducción de transferencia por sesión de **1 011 683 B a 87 589 B (−91,34 %)**, Lighthouse 100 en móvil y escritorio, y reducción estimada SWDM v4 de **0,149931 a 0,012981 g CO₂e/sesión**.
  - Aceptación formal de US-001 a US-015 registrada en la reunión de cierre del 30/11/2026 por el Director de Proyecto / PO (Marco Jhair Martinez Llanos) junto a los 5 integrantes del equipo.
- **Cambios al alcance (re-baselining documentado):**
  - Se formalizó el re-baselining en los documentos versionados `V_1_1_0` (`02. Acta de constitución`, `01 Transformando a ágil`, `03 Registro de riesgos` y `04 Presupuesto del proyecto`).
  - Las historias **US-016 a US-023** (motor metaheurístico VRPTW/Green VRP, visualización en mapa Leaflet y re-optimización dinámica en tiempo real) permanecen priorizadas en el backlog como siguiente fase evolutiva, garantizando que el cierre entregue una base operativa estable, probada y desplegada.
- **Información de calidad (defectos y verificación):**
  - En el Sprint 4 la suite E2E detectó mensajes técnicos poco claros ante fallos de red y HTTP 503 durante el arranque en frío de Render; se corrigió el cliente HTTP con manejo amigable y pruebas de regresión.
  - Verificación técnica vigente: pruebas automatizadas de backend (SQLite y PostgreSQL aislado, cobertura > 90 %), pruebas unitarias frontend (Vitest), análisis estático (`ruff`, ESLint, CodeQL), E2E Playwright en Chromium/Firefox/WebKit y auditoría WCAG 2.1 AA / OWASP Top 10.

## 2. Información de Cronograma

- **Actividades/Hitos planificados vs. completados:**
  - **Sprints 1 a 3 (25/08 – 17/11):** completados con SPI acumulado de **1,0000** (PV = EV = S/ 99 330).
  - **Sprint 4 (09/11 – 23/11 planificado):** las 23 tarjetas técnicas cerraron en `Done` al 29/11 (+6 días calendario respecto al fin nominal del sprint, sin retrasar el hito final de sustentación del 30/11).
  - **Paquete de Cierre (30/11):** en consolidación final el 30/11 (reversionado documental, gráficos reproducibles, guiones y producción del video MP4); por regla 0/100 de EV su valor ganado (S/ 14 190) se reconoce al completar la entrega audiovisual y el merge final.
- **Causa raíz de las desviaciones:** concentración de esfuerzos en la estabilización del despliegue automático Vercel/Render (corrección de promoción por API ante fallo de identidad CLI), validación E2E multi-navegador y cierre simultáneo de documentación.
- **Impacto en próximos hitos o ruta crítica:** SV acumulado de **−S/ 14 190** y SPI acumulado de **0,9000** (estado Ámbar). La ruta crítica converge en el congelamiento de código a las 13:00 del 30/11, generación del video MP4 y sustentación de 14:00 a 15:00.
- **Acciones correctivas y preventivas:** congelamiento de cambios en `main` a las 13:00, precalentamiento periódico de la API en Render desde las 13:30 para mitigar el arranque en frío (38 s), y plan B local con Docker Compose.

## 3. Información de Costos (Escenario Simulado Declarado)

- **Fondos ejecutados en este periodo (18–30/11):** AC del periodo de **S/ 37 800** (Sprint 4: S/ 31 600 + Cierre en curso: S/ 6 200), frente a un PV del periodo de **S/ 42 570** y un EV de **S/ 28 380**.
- **Evolución histórica acumulada (S1 → Cierre):** el AC acumulado alcanza **S/ 140 100** (88,15 % del BAC de S/ 158 928) frente a un EV de **S/ 127 710** (80,36 % del BAC), generando un **CV de −S/ 12 390** y un **CPI de 0,9116**.
- **Causa raíz de la variación:** curva de aprendizaje inicial en FastAPI/Docker (S1: −S/ 1 815), retrabajo de integración y paginación (S2: −S/ 2 730), compensado parcialmente por reutilización en S3 (+S/ 1 575), y sobrecosto técnico en S4 por CI/CD cloud, E2E multi-navegador y auditoría Green IT (−S/ 3 220), más el esfuerzo de cierre documental en curso.
- **Impacto en presupuesto y reserva de contingencia:** la proyección seleccionada **EAC₁ = BAC / CPI = S/ 174 346,67** arroja un **VAC de −S/ 15 418,67**, absorbible dentro de la reserva de contingencia de **S/ 17 028** (saldo remanente proyectado de **S/ 1 609,33**), manteniéndose ampliamente por debajo del techo presupuestal del Acta (S/ 500 000).
- **Acciones correctivas/preventivas:** limitar estrictamente el trabajo restante del cierre a los entregables evaluados (video, documentación y verificación) sin incorporar cambios no aprobados en producción.

## 4. Proyección (Look Ahead)

- **Logros/Entregables planificados para el cierre inmediato (30/11/2026):**
  1. Integración mediante PR de la revisión documental y mejoras verificadas antes de las 13:00.
  2. Producción y publicación del video MP4 (~5 min) en `docs/05 Video proyecto/`.
  3. Precalentamiento de producción y sustentación oral de 20 minutos (14:00–15:00).
- **Costos planificados para el próximo periodo:** ejecución remanente dentro del paquete de cierre presupuestado en **S/ 14 190** (con **S/ 6 200** ya ejecutados en el escenario simulado y **S/ 7 990** de margen restante de paquete; ningún gasto adicional sin aprobación del PO).

## 5. Riesgos, Incidentes y Comentarios

- **Nuevos riesgos identificados:**
  - *Arranque en frío en Render (38 s):* mitigado con sondeo periódico cada 5 min antes y durante la sustentación.
  - *Caducidad de la base PostgreSQL free de Render a 30 días:* documentado como riesgo de transición operativa en el Reporte Final (`06`).
- **Nuevos incidentes (Issues) resueltos:** corrección de mensajes de red/HTTP 503 y migración de la promoción de Vercel a API `/v10/projects/.../promote/...` tras fallo de identidad de la CLI.
- **Comentarios relevantes:** el proyecto integra criterios de sostenibilidad (Green IT + enfoque hacia cero carbono neto), seguridad (OWASP Top 10), accesibilidad (WCAG 2.1 AA) y calidad (ISO/IEC 25010), alineados con la rúbrica de competencias de ingeniería.

**Referencias verificables:** [Workflows GitHub Actions](https://github.com/jmartinez278/Ecolog-stica_Lima/actions) · [Tablero Jira ECO](https://jhonpaitanrcm.atlassian.net/jira/software/c/projects/ECO/boards/2/backlog) · [Datos EVM](./datos/evm.csv)

---

## Historial de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 1.0.0 | 29/11/2026 | Equipo EcoLogística Lima | Emisión inicial del reporte de estado con costo de referencia presupuestario. |
| 1.0.0 (rev. 2) | 30/11/2026 | Equipo EcoLogística Lima | Incorporación del escenario simulado declarado (AC, horas, EAC), comparación histórica S1–S4, registro de aceptación de cierre y criterios de sostenibilidad. |
