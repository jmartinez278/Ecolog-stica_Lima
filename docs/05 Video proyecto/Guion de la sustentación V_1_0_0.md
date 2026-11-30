[← Volver al README principal](../../README.md)

# Guion de la Sustentación Final — EcoLogística Lima (20 minutos)

- **Proyecto:** EcoLogística Lima — DistriRápido S.A.C. (Grupo G2103)
- **Fecha y Hora:** Lunes 30/11/2026 · 14:00 – 15:00 (20 min exactos: **10 min gestión y cierre + 10 min demostración técnica**)
- **Integrantes (participación oral individual equilibrada):**
  1. **Marco Jhair Martinez Llanos** — Director de Proyecto / PO
  2. **Jhon Robert Paitan Montes** — Backend / DevOps / CI-CD
  3. **Luis Antony Gonzalo Guerrero** — Frontend / UX / Accesibilidad
  4. **Rodrigo Vladimir Arce Curi** — QA / E2E Playwright / Seguridad
  5. **Piero Pool Chaupis Leguía** — Arquitectura / Datos / Green IT
- **Versión:** 1.0.0 · **Fecha:** 30/11/2026

---

## Protocolo previo (13:00 – 14:00)

- **13:00:** Congelamiento absoluto de `main`. Verificar que CI, Tests, CodeQL, Green IT y Deploy estén en verde.
- **13:30 (repetir cada 5 min hasta las 15:00):** Precalentar Render para eliminar el arranque en frío de 38 s:
  ```bash
  curl -s https://ecologistica-lima-api-ktea.onrender.com/health
  ```
- **Plan B (si falla internet o Render/Vercel):** levantar entorno local con `docker compose up` (`http://localhost:5173` y `http://localhost:8000/docs`).
- **Plan C (si falla entorno local):** reproducir `docs/05 Video proyecto/EcoLogistica Lima - Pitch y Demo V_1_0_0.mp4`.

---

## Bloque 1 — Exposición de Gestión Híbrida y Cierre (0:00 – 10:00 | 10 min)

| Minuto | Expositor | Tema y Evidencia en Pantalla | Competencia de Rúbrica que Sustenta |
|---|---|---|---|
| **0:00 – 2:30** | **Marco Jhair Martinez Llanos** | **Contexto, Enfoque Híbrido y Re-baselining (`Acta V_1_1_0`, `01 Estado`, `02 Variación`):** problema de última milla en Lima Este (250+ entregas/día, 3,5 t CO₂/mes), enfoque híbrido (gobernanza predictiva + 4 sprints Scrum), decisión transparente de re-baselining (`US-001–US-015` aceptadas y en producción; `US-016–US-023` en backlog Fase 2) y restricciones realistas (salud/seguridad vial, TCO, cero carbono neto). | **Comp. 3** (ética y decisiones responsables), **Comp. 4** (discurso oral efectivo), **Comp. 12.1** (restricciones realistas integrales). |
| **2:30 – 5:30** | **Piero Pool Chaupis Leguía** | **EVM y Tableros Híbridos (`03 EVM`, `04 Tableros`):** declarar explícitamente el escenario simulado de AC/horas; mostrar Curva S (`evm-tendencia.png`), Burbujas SPI/CPI/CSI (`burbujas-spi-cpi-csi.png`) y Medidores (`gauges-spi-cpi.png`): BAC S/ 158 928, PV S/ 141 900, EV S/ 127 710, AC S/ 140 100, **SPI = 0,9000**, **CPI = 0,9116**, **CSI = 0,8204**. Explicar por qué se elige **EAC₁ = S/ 174 346,67** (desviación de costo típica; VAC −S/ 15 418,67 cubierto por reserva de S/ 17 028) y TCPI = 1,658. | **Comp. 4.1/4.2** (informes complejos con rigor cuantitativo), **Comp. 12.1** (costo del ciclo de vida y control económico). |
| **5:30 – 8:00** | **Rodrigo Vladimir Arce Curi** | **Radiadores Ágiles, Usabilidad y Calidad (`05 Radiadores`, `06 Final`):** Burndown/Burnup y cuello de botella en QA resuelto con CI automático (23 tarjetas `Done`); Mood Chart de los 5 integrantes (`mood-chart.png`, promedio final 3,8/5); Usabilidad **SUS = 74,2 (Grado B — Bueno, escenario simulado declarado)**; calidad OWASP Top 10, WCAG 2.1 AA, SonarCloud y Playwright ×3 navegadores. | **Comp. 2.1/2.2** (trabajo colaborativo mediado por TIC), **Comp. 4.3** (recursos de soporte claros). |
| **8:00 – 10:00** | **Luis Antony Gonzalo Guerrero** | **Sostenibilidad Green IT y Lecciones Aprendidas (`07 Lecciones`, Informe Green IT):** mostrar reducción medida de **1 011 683 → 87 589 B (−91,34 %)**, Lighthouse 100 y SWDM v4 (0,15 → 0,013 g CO₂e/sesión); resumir 3 lecciones concretas (registro de horas/Story Points por sprint, mitigación de arranque en frío de Render 38 s y respaldo por vencimiento de BD free a 30 días). | **Comp. 9.1/9.2** (procesos ecoeficientes y evaluación de impacto ambiental global), **Comp. 2.1** (aprendizaje de experiencia). |

---

## Bloque 2 — Demostración Técnica End-to-End en Vivo (10:00 – 20:00 | 10 min)

| Minuto | Expositor | Recorrido Técnico en Vivo (`https://ecologistica-lima.vercel.app`) | Competencia que Sustenta |
|---|---|---|---|
| **10:00 – 12:30** | **Luis Antony Gonzalo Guerrero** | **Acceso, Panel de Indicadores y Emisiones CO₂:** login seguro (JWT en memoria), explicación de arquitectura frontend (lazy loading, Suspense, paginación `usePagedList`, accesibilidad WCAG AA) y recorrido del Dashboard operativo + tarjeta de estimación de emisiones CO₂ (factores IPCC/DEFRA/MINAM). | **Comp. 9** (sostenibilidad), **Comp. 12.2** (diseño creativo y restricciones realistas). |
| **12:30 – 15:30** | **Jhon Robert Paitan Montes** | **Flujo Operativo Completo + Arquitectura Backend:** crear/editar vehículo y pedido con selector paginado de clientes en producción; abrir Swagger (`/docs`) y explicar brevemente arquitectura desacoplada (`router → service → repository`), ETag privado, Gzip/Brotli, migraciones Alembic y persistencia real en PostgreSQL. | **Comp. 12.2** (diseño modular y desacoplado), **Comp. 4.3** (explicación técnica clara). |
| **15:30 – 18:00** | **Rodrigo Vladimir Arce Curi** | **CI/CD, Pruebas Multi-navegador y Seguridad:** mostrar GitHub Actions (`ci.yml`, `tests.yml` con PostgreSQL + Playwright Chromium/Firefox/WebKit, `codeql.yml`, `green-audit.yml` y `deploy-production.yml` con promoción por API Vercel tras smoke test) y limpieza de repositorio (`.gitignore` sin secretos ni dependencias). | **Comp. 3.2** (ética profesional, seguridad y marco normativo), **Comp. 12.2**. |
| **18:00 – 20:00** | **Marco Jhair Martinez Llanos** | **Cierre, Transición Operativa y Preguntas:** resumir guía de despliegue (`.github/DEPLOYMENT.md`), riesgo de caducidad a 30 días de BD free en Render, hoja de ruta Fase 2 (`US-016–US-023`) y abrir espacio de preguntas con escucha respetuosa. | **Comp. 4.4** (escucha e interacción respetuosa), **Comp. 3.3** (impacto local y global). |

---

## Banco de Respuestas Rápidas (Preguntas Probables del Jurado)

1. **¿Por qué React + FastAPI + PostgreSQL en lugar de MERN?**
   - Fue validado y aceptado por el docente; Python/FastAPI prepara naturalmente el backend para la Fase 2 de optimización matemática (VRPTW/OR-Tools) y PostgreSQL garantiza integridad referencial y soporte futuro PostGIS.
2. **¿Por qué CPI = 0,9116 y SPI = 0,9000, y por qué eligieron EAC₁?**
   - Se declara transparentemente que AC y horas son un escenario simulado coherente con el presupuesto. La variación de costo es típica (CPI < 1 en los 5 cortes), mientras que el desfase de cronograma se concentra solo en el paquete de cierre (regla 0/100). Usar `BAC / (CPI × SPI)` castigaría doblemente la misma brecha. Con `EAC₁ = S/ 174 346,67`, el VAC (`−S/ 15 418,67`) cabe en la reserva de contingencia de S/ 17 028.
3. **¿Cómo se mide Green IT y cómo se conecta con cero carbono neto?**
   - Se audita automáticamente con Lighthouse CI y presupuestos de transferencia; la reducción de 1 011 683 → 87 589 bytes (−91,34 %) disminuye la energía operativa e incorporada estimada bajo SWDM v4 (0,194 + 0,106 kWh/GB; 494 g CO₂e/kWh). En operación logística, el sistema estima emisiones por entrega con factores IPCC/DEFRA/MINAM como base cuantitativa hacia cero carbono neto.
4. **¿Qué restricciones realistas (salud, seguridad pública, costo del ciclo de vida) considera el diseño?**
   - **Salud y seguridad pública:** control de capacidad de carga en vehículos (evita sobrepeso) y registro de licencias vigentes de conductores. **Costo del ciclo de vida (TCO):** uso de stack open-source y capas gratuitas verificadas con transición planificada. **Calidad y ética:** OWASP Top 10 (JWT en memoria, sin secretos en Git, redacción `redact.mjs`), WCAG 2.1 AA e ISO/IEC 25010.

---

## Historial de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 1.0.0 | 30/11/2026 | Equipo EcoLogística Lima | Creación del guion de sustentación de 20 minutos con reparto por integrante, protocolos Plan B/C y mapeo a la rúbrica de competencias. |
