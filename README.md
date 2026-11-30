# EcoLogística Lima

**Versión del proyecto:** 1.5.0 · **Revisión del README:** 1.5.2 · **Actualizado:** 30/11/2026

[![ECO - CI](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/workflows/ci.yml)
[![ECO - Tests](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/workflows/tests.yml)
[![ECO - Deploy production](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/workflows/deploy-production.yml/badge.svg)](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/workflows/deploy-production.yml)
[![CodeQL](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/workflows/codeql.yml)
[![Green IT](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/workflows/green-audit.yml/badge.svg?branch=main)](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/workflows/green-audit.yml)

**Aplicación:** [Abrir EcoLogística Lima](https://ecologistica-lima.vercel.app) · **API:** [Swagger](https://ecologistica-lima-api-ktea.onrender.com/docs)

### Índice navegable

- [Alcance del MVP (Entregado vs. Backlog)](#alcance-del-mvp) · [Stack Tecnológico](#stack-tecnológico) · [Arquitectura General](#arquitectura-general)
- [Fase 01: Inicio y Documentación](#documentación-del-proyecto) · [Fase 02: Planificación](#fase-02-planificación-del-proyecto)
- [Fase 03: Implementación (Sprints 1–4 y Green IT)](#entregables-del-sprint-1) · [Fase 04: Cierre del proyecto](#cierre-del-proyecto)
- [Fase 05: Video y Guiones de Sustentación](#evidencia-audiovisual-y-sustentación) · [Despliegue y CI/CD](#despliegue-y-cicd) · [Equipo](#equipo)

**EcoLogística Lima** es un proyecto de software orientado a la optimización sostenible de rutas de distribución de última milla para el escenario empresarial de **DistriRápido S.A.C.**

La solución busca mejorar la planificación logística mediante la gestión de pedidos, vehículos y conductores. La generación de rutas optimizadas, re-optimización ante incidencias, visualización cartográfica e indicadores económicos y ambientales pertenecen a etapas posteriores del MVP.

---

## Objetivo

Diseñar y desarrollar un MVP capaz de optimizar rutas de distribución considerando simultáneamente:

- Distancia recorrida.
- Tiempo de entrega.
- Capacidad de los vehículos.
- Ventanas de tiempo.
- Disponibilidad de conductores.
- Consumo de combustible.
- Emisiones de CO₂.
- Prioridad de pedidos.
- Restricciones de seguridad e infraestructura vial.
- Cambios operativos durante la ejecución.

---

## Alcance del MVP

El alcance se re-alineó formalmente en el cierre (`V_1_1_0`) distinguiendo los módulos **entregados y verificados en producción** de las capacidades evolutivas diferidas al backlog de Fase 2:

### Entregado y verificado al cierre (US-001 a US-015 + Panel de Indicadores y Emisiones)

1. **Autenticación y seguridad JWT** (token en memoria, RBAC, protección OWASP Top 10).
2. **Panel de indicadores operativos y sostenibilidad** (`GET /api/v1/dashboard/summary`): KPIs de pedidos por estado, capacidad de flota, conductores activos, distribución de clientes por distrito y estimación metodológica de emisiones de CO₂e (factores DEFRA/IPCC 2024 y guía MINAM Perú).
3. **Gestión de flota (vehículos)** con capacidad, estado, filtros y paginación eficiente.
4. **Gestión de pedidos** con asociación a clientes, estados operativos y paginación.
5. **Gestión de conductores** (datos, licencia, disponibilidad).
6. **Gestión de clientes** (dirección, contacto, unicidad de correo electrónico).
7. **Optimización Green IT y calidad continua** (−91,34 % bytes/sesión, Lighthouse 100, SWDM v4, CI/CD Vercel/Render y E2E en 3 navegadores).

### Backlog evolutivo — Fase 2 (US-016 a US-023, fuera de alcance de cierre)

8. Generación de rutas optimizadas (VRPTW / Green VRP).
9. Visualización cartográfica de rutas en mapa (Leaflet + OpenStreetMap).
10. Re-optimización dinámica ante incidencias de tráfico en tiempo real.
11. Reportes PDF de sostenibilidad y plan de compensación de carbono.

---

## Stack Tecnológico

| Capa | Tecnología |
|---|---|
| Frontend | React + TypeScript |
| Backend | Python + FastAPI |
| Base de datos | PostgreSQL |
| Optimización futura | Python |
| Mapas futuros | Leaflet + OpenStreetMap |
| API | REST / JSON |
| Documentación API | OpenAPI |
| Pruebas Backend | Pytest |
| Pruebas Frontend | Vitest / React Testing Library |
| Pruebas E2E y monitoreo | Playwright (Chromium, Firefox, WebKit) |
| Análisis estático | ESLint + typescript-eslint, ruff |
| Contenedores | Docker |
| CI/CD | GitHub Actions: `ci.yml`, `tests.yml`, `deploy-production.yml` |
| Despliegue | Vercel (frontend) y Render (API + PostgreSQL) |

---

## Arquitectura General

```mermaid
flowchart LR
    U[Usuarios] -->|HTTPS| FE[React + TypeScript]

    FE -->|REST / JSON| API[FastAPI]

    API --> AUTH[Autenticación y Autorización]
    API --> DOMAIN[Servicios de Dominio]
    API --> OPT[Motor de Optimización Python]

    DOMAIN --> DB[(PostgreSQL)]
    OPT --> DB

    API --> EXT[Servicios de Tráfico / Geocodificación]
    FE --> MAP[Leaflet / OpenStreetMap]
```

El diagrama representa la arquitectura objetivo del MVP; el Sprint 1 implementa interfaz, API, autenticación, servicios y persistencia. El optimizador, las integraciones externas y el mapa quedan pendientes. La arquitectura utiliza separación entre:

- Interfaz de usuario.
- API.
- Servicios de dominio.
- Motor de optimización.
- Persistencia.
- Integraciones externas.

---

## Requisitos Clave

### Rendimiento

- Generación de rutas: **≤ 45 segundos** para hasta 150 pedidos y 15 vehículos.
- Re-optimización: **< 30 segundos**.

### Escalabilidad

La arquitectura debe contemplar crecimiento hasta:

- **1,000 pedidos diarios**.
- **50 vehículos**.

### Disponibilidad

- Objetivo: **99.5%** durante el horario operativo de 5:00 AM a 10:00 PM.

### Seguridad

- Autenticación.
- Autorización RBAC/ABAC.
- HTTPS/TLS.
- Protección frente a OWASP Top 10.
- Auditoría de operaciones críticas.

### Accesibilidad

- WCAG 2.1 nivel AA.

---

## Usuarios Principales

| Rol | Responsabilidad |
|---|---|
| Administrador | Usuarios, roles y configuración |
| Operador Logístico | Pedidos, flota y generación de rutas |
| Supervisor | Supervisión de rutas e indicadores |
| Conductor | Consulta de rutas y paradas asignadas |
| Gerencia | KPIs, costos y sostenibilidad |
| Auditor | Consulta de trazabilidad |

---

## Estructura del repositorio

```text
Ecolog-stica_Lima/
├── .github/workflows/        ci.yml · tests.yml · deploy-production.yml · codeql.yml · green-audit.yml
├── src/
│   ├── backend/              FastAPI: app/ (api → services → repositories), alembic/, tests/
│   └── frontend/             React + TypeScript: src/, e2e/ (Playwright), playwright.config.ts
├── scripts/                  CD, auditorías, arranque E2E y comprobación de enlaces
├── docs/
│   ├── 01 Inicio/
│   ├── 02 Planificación/
│   ├── 03 Implementación/    Sprints 1–3 e Inspección 04 (Green IT)
│   ├── 03 Inplementación/    Sprint 4 (ruta exacta exigida por la consigna)
│   └── 04 Cierre/            Informes y evidencias de cierre
├── .gitignore
└── README.md
```

---

## Fase 02: Planificación del Proyecto

Los cuatro entregables obligatorios de la consigna de planificación se encuentran en `docs/02 Planificación/`. Cada documento incluye un enlace de retorno a este README.

| Entregable | Documento |
|---|---|
| 1. Transformación ágil, historias, BDD y DoD | [01 Transformando a ágil V_1_1_0](<docs/02 Planificación/01 Transformando a ágil V_1_1_0.md>) |
| 2. Configuración y evidencias de Jira | [02 Artefactos Jira V_1_0_2](<docs/02 Planificación/02 Artefactos Jira V_1_0_2.md>) |
| 3. Matriz de riesgos y respuestas | [03 Registro de riesgos V_1_1_0](<docs/02 Planificación/03 Registro de riesgos V_1_1_0.md>) |
| 4. Presupuesto financiero del MVP | [04 Presupuesto del proyecto V_1_1_0](<docs/02 Planificación/04 Presupuesto del proyecto V_1_1_0.md>) |

**Estado y alcance temporal:** actualizados a `V_1_1_0` al cierre (30/11/2026) con el re-baselining de alcance, riesgos de transición y conciliación EVM simulada declarada. El documento adicional [Seguimiento Jira Sprint 2](<docs/02 Planificación/Anexos/Seguimiento Jira Sprint 2 V_1_0_3.md>) es un anexo histórico de seguimiento.

## Documentación del Proyecto

| Documento | Contenido |
|---|---|
| 01 | Selección y justificación del enfoque híbrido |
| 02 | [Acta de constitución V_1_1_0](<docs/01 Inicio/02. Acta de constitución V_1_1_0.md>) |
| 03 | Visión del producto |
| 04 | Supuestos y restricciones |
| 05 | Registro de interesados |
| 06 | Requisitos funcionales |
| 07 | Requisitos no funcionales |
| 08 | Usuarios, roles y permisos |
| 09 | Reglas de negocio y trazabilidad |
| 10 | [Evaluación y selección del stack V_1_1_0](<docs/01 Inicio/10. Stack tecnológico V_1_1_0.md>) |
| 11 | Diseño de base de datos |
| 12 | Arquitectura C4 |
| 13 | Análisis multidimensional de restricciones |

### Entregables del Sprint 1

| Documento | Enlace relativo |
|---|---|
| Informe de estado del proyecto | [01 Informe de estado del proyecto V_1_0_0](<docs/03 Implementación/Sprint 1/01 Informe de estado del proyecto V_1_0_0.md>) |
| Registro de impedimentos | [02 Registro de Impedimentos V_1_0_0](<docs/03 Implementación/Sprint 1/02 Registro de Impedimentos V_1_0_0.md>) |
| Revisión del Sprint | [03 Revisión del Sprint V_1_0_0](<docs/03 Implementación/Sprint 1/03 Revisión del Sprint V_1_0_0.md>) |
| Retrospectiva del Sprint | [04 Retrospectiva del Sprint V_1_0_0](<docs/03 Implementación/Sprint 1/04 Retrospectiva del Sprint V_1_0_0.md>) |

La revisión documenta el estado **antes** de la presentación del 29/09/2026. La retrospectiva contiene un análisis y plan de acción; sus responsables y acuerdos requieren confirmación del equipo.

### Entregables del Sprint 2

| Documento | Enlace relativo |
|---|---|
| Informe de estado del proyecto | [01 Informe de estado del proyecto V_1_0_0](<docs/03 Implementación/Sprint 2/01 Informe de estado del proyecto V_1_0_0.md>) |
| Registro de impedimentos | [02 Registro de Impedimentos V_1_0_0](<docs/03 Implementación/Sprint 2/02 Registro de Impedimentos V_1_0_0.md>) |
| Revisión del Sprint | [03 Revisión del Sprint V_1_0_0](<docs/03 Implementación/Sprint 2/03 Revisión del Sprint V_1_0_0.md>) |
| Retrospectiva del Sprint | [04 Retrospectiva del Sprint V_1_0_0](<docs/03 Implementación/Sprint 2/04 Retrospectiva del Sprint V_1_0_0.md>) |

El [seguimiento Jira del Sprint 2](<docs/02 Planificación/Anexos/Seguimiento Jira Sprint 2 V_1_0_3.md>) recoge las cinco historias, Story Points y estado del tablero consultado el 06/10/2026. La documentación distingue funcionalidades implementadas de historias formalmente aceptadas; la demostración y retrospectiva del equipo siguen sin evidencia de realización.

Jira programó el Sprint 2 del **22/09/2026 a las 19:59:45** al **06/10/2026 a las 19:59:35**, hora de Lima. Los registros de implementación tienen fecha del 06/10; no se atribuye desarrollo a días anteriores sin evidencia. **Una historia solo se cierra cuando cumple todos los puntos aplicables del Definition of Done**; los escenarios BDD están incluidos en DoD-10. Los pendientes sin fecha propia en Jira requieren replanificación si exceden el fin programado.

Para ejecutar el proyecto, consultar las instrucciones técnicas del [backend](src/backend/README.md) y el [frontend](src/frontend/README.md). Los criterios oficiales de aceptación y el Definition of Done están en [Transformando a ágil V_1_1_0](<docs/02 Planificación/01 Transformando a ágil V_1_1_0.md>). Las capturas de planificación, identificadas según su contenido real, están en [Artefactos Jira](<docs/02 Planificación/02 Artefactos Jira V_1_0_2.md>).

La verificación técnica del 29/09/2026 pasó con Docker Compose, PostgreSQL aislado, API y frontend: 9 pruebas backend (91,35 % de cobertura), 4 pruebas frontend, build y un recorrido HTTP de US-001 a US-010. La interfaz cargó y navegó sin desbordamiento horizontal a 360 px en el navegador probado. A las 15:04 (hora de Lima) se repitieron el arranque, las pruebas y el build en otro proyecto Compose aislado. La demostración ante interesados y la reunión de retrospectiva del equipo siguen sin evidencia de realización.

Para Sprint 2, la revisión del 06/10/2026 ejecutó 14 pruebas backend con 92,41 % de cobertura total sobre SQLite y PostgreSQL aislado, 5 pruebas frontend, build y arranque de Compose. Los módulos backend afectados por conductores y clientes obtuvieron 96–100 % de cobertura. API, OpenAPI, inicio de sesión, listas y proxy respondieron en `localhost`; los detalles están en el [informe de estado y detalle técnico](<docs/03 Implementación/Sprint 2/01 Informe de estado del proyecto V_1_0_0.md>). En el corte histórico del 06/10/2026, ECO-17 a ECO-21 estaban en `In Review / QA` y sin responsable; ese estado no representa el corte actual del tablero.

---

## Modelo de Datos Principal

La base de datos contempla, entre otras, las siguientes entidades:

- Usuarios.
- Roles.
- Vehículos.
- Conductores.
- Clientes.
- Pedidos.
- Rutas.
- Paradas.
- Incidencias.
- Registros de emisiones.
- Auditoría.

PostgreSQL se utiliza como sistema gestor principal y se contempla **PostGIS** como extensión futura en caso de requerirse consultas geoespaciales avanzadas.

---

## API

El backend de los Sprints 1 y 2 es una API REST desarrollada con FastAPI.

Grupos de recursos de la arquitectura objetivo (`auth`, `vehiculos`, `pedidos`, `conductores` y `clientes` están implementados hasta el Sprint 2):

```text
/api/v1/auth
/api/v1/usuarios
/api/v1/roles
/api/v1/vehiculos
/api/v1/conductores
/api/v1/clientes
/api/v1/pedidos
/api/v1/rutas
/api/v1/incidencias
/api/v1/dashboard
/api/v1/emisiones
/api/v1/reportes
/api/v1/auditoria
```

FastAPI permitirá generar documentación OpenAPI para facilitar la validación e integración del frontend.

---

## Motor de Optimización (Backlog Fase 2 — Diseño Objetivo)

El componente de optimización se diseña desacoplado de la capa HTTP para su implementación en la Fase 2 (US-016 a US-023), sin formar parte del incremento operativo de cierre v1.5.0. Contempla variantes de VRPTW y Green VRP (distancia, tiempo, combustible, emisiones, ventanas de tiempo, capacidad y seguridad).

---


## Equipo

- **Marco Jhair Martinez Llanos** — Director de Proyecto / Product Owner
- **Jhon Robert Paitan Montes** — Backend / DevOps / CI-CD
- **Luis Antony Gonzalo Guerrero** — Frontend / UX / Accesibilidad
- **Rodrigo Vladimir Arce Curi** — QA / E2E Playwright / Seguridad
- **Piero Pool Chaupis Leguía** — Arquitectura / Datos / Green IT

La conformación de los cinco integrantes queda formalizada en el [Acta de Constitución V_1_1_0](<docs/01 Inicio/02. Acta de constitución V_1_1_0.md>).

---

## Validación técnica del Sprint 3

**Entrega del proyecto:** Sprint 3 en revisión previa. La documentación exigida está centralizada en [`docs/03 Implementación/Sprint 03`](<docs/03 Implementación/Sprint 03/>).

La actualización del esquema utiliza migraciones Alembic explícitas y un índice que impide correos duplicados de clientes.

## Estado

### Entrega consolidada del Sprint 3

El [informe oficial de calidad](<docs/03 Implementación/Sprint 03/03 Calidad de código V_1_0_0.md>) reúne la evaluación del Sprint 3. El análisis real de SonarCloud sobre la revisión `fd9ede18` registra Quality Gate aprobado, cobertura global de 81,6 %, cobertura de código nuevo de 92,9 %, duplicación de 0,0 % y cero problemas abiertos.

### Entregables del Sprint 3

| Criterio | Documento |
|---|---|
| Revisión del sprint | [01 Revisión del Sprint V_1_0_0](<docs/03 Implementación/Sprint 03/01 Revisión del Sprint V_1_0_0.md>) |
| Retrospectiva | [02 Retrospectiva del Sprint V_1_0_0](<docs/03 Implementación/Sprint 03/02 Retrospectiva del Sprint V_1_0_0.md>) |
| Calidad de código | [03 Calidad de código V_1_0_0](<docs/03 Implementación/Sprint 03/03 Calidad de código V_1_0_0.md>) |
| Seguridad OWASP 2025 | [04 OWASP V_1_0_0](<docs/03 Implementación/Sprint 03/04 OWASP V_1_0_0.md>) |
| Accesibilidad WCAG | [05 WCAG V_1_0_0](<docs/03 Implementación/Sprint 03/05 WCAG V_1_0_0.md>) |

La carpeta de Sprint 3 contiene únicamente los cinco documentos solicitados por la consigna y dos capturas de SonarCloud utilizadas dentro de los informes. El informe de calidad distingue las métricas demostradas por SonarCloud de requisitos operativos todavía no comprobados, como disponibilidad mensual, recuperación, CPU y latencia P95.

### Inspección 04 — Reducción del impacto ambiental (Green IT, v1.0.0)

| Entregable | Documento |
|---|---|
| Informe de reducción del impacto ambiental | [01 Informe de reduccion del impacto ambiental V_1_0_0](<docs/03 Implementación/reduccion del impacto ambiental/01 Informe de reduccion del impacto ambiental V_1_0_0.md>) |
| Estándares de ingeniería de software | [02 Estandares Ingeniería de software V_1_0_0](<docs/03 Implementación/reduccion del impacto ambiental/02 Estandares Ingeniería de software V_1_0_0.md>) |
| Auditoría continua | [`.github/workflows/green-audit.yml`](.github/workflows/green-audit.yml) y [`lighthouserc.json`](lighthouserc.json) |

Las mediciones locales vigentes están en `evidencias/validacion-20261110/` de los informes. La sesión completa pasa de 1.011.683 a 87.589 bytes (−91,34 %), con Lighthouse 100 en móvil y escritorio y todos los presupuestos aprobados. SWDM v4 estima 0,149931 → 0,012981 g CO2e/sesión bajo los supuestos declarados. Se validaron 59 pruebas backend por motor (94,53 % de cobertura), 32 frontend, build y 33 comprobaciones de navegador. La rama `sprint-4` está publicada. Los cuatro workflows del commit `6e96807` terminaron correctamente en GitHub, incluidos los reportes Green IT; esto no acredita aceptación formal ni un despliegue externo.

**Fase del incremento técnico al 06/10/2026:** incremento técnico del Sprint 2 publicado en `sprint-2` e integrado en `main`. Incorpora US-011 a US-015 sobre la base técnica del Sprint 1; la aceptación formal y el estado de Jira siguen pendientes de conciliación.

Los documentos de definición inicial se encuentran en `docs/01 Inicio/`, la planificación en `docs/02 Planificación/` y los entregables de esta iteración en `docs/03 Implementación/`.

## Sprint 4 — Implementación, calidad, despliegue y cierre

Los cuatro entregables están en [`docs/03 Inplementación/Sprint 4/`](<docs/03 Inplementación/Sprint 4/>), la ruta exacta que indica la consigna. Cada documento enlaza de vuelta a este README.

| Entregable | Documento |
|---|---|
| Revisión del Sprint | [01 Revisión del Sprint V_1_0_0](<docs/03 Inplementación/Sprint 4/01 Revisión del Sprint V_1_0_0.md>) |
| Retrospectiva del Sprint | [02 Retrospectiva del Sprint V_1_0_0](<docs/03 Inplementación/Sprint 4/02 Retrospectiva del Sprint V_1_0_0.md>) |
| Pruebas E2E y monitoreo con Playwright | [03 Analisis PlayWrigth V_1_0_0](<docs/03 Inplementación/Sprint 4/03 Analisis PlayWrigth V_1_0_0.md>) |
| Evaluación cuantitativa de usabilidad (SUS) | [04 Usabilidad V_1_0_0](<docs/03 Inplementación/Sprint 4/04 Usabilidad V_1_0_0.md>) |

| Workflow | Propósito | Disparadores | Estado |
|---|---|---|---|
| [`ci.yml`](.github/workflows/ci.yml) | Lint (ruff, ESLint), análisis estático, build de backend y frontend, validación y auditoría de dependencias | `push` y `pull_request` a `main`/`develop` | [![CI](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/workflows/ci.yml) |
| [`tests.yml`](.github/workflows/tests.yml) | pytest (SQLite y PostgreSQL), Vitest, E2E Playwright en Chromium/Firefox/WebKit con reportes como artifacts; monitoreo de producción cada 6 h | `push`, `pull_request`, `schedule` | [![Tests](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/workflows/tests.yml) |
| [`deploy-production.yml`](.github/workflows/deploy-production.yml) | Despliegue a Render y Vercel con GitHub Secrets, smoke, promoción y verificación Playwright sobre producción | Tras CI/Tests de un `push` a `main`, tags `v*` o manual | [![Deploy](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/workflows/deploy-production.yml/badge.svg)](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/workflows/deploy-production.yml) |

Ejecutar la suite E2E localmente (desde `src/frontend`): `npx playwright install` y `npm run e2e`; contra producción, solo pruebas de lectura: `E2E_BASE_URL=https://ecologistica-lima.vercel.app npm run e2e:prod`. Detalles en el [README del frontend](src/frontend/README.md).

## Cierre del proyecto

Los siete entregables se encuentran en `docs/04 Cierre/`. Cada informe incluye un enlace de retorno a este README.

| Entregable | Documento |
|---|---|
| Reporte de Estado | [01 Reporte de Estado V_1_0_0](<docs/04 Cierre/01 Reporte de Estado V_1_0_0.md>) |
| Reporte de Variación | [02 Reporte de Variación V_1_0_0](<docs/04 Cierre/02 Reporte de Variación V_1_0_0.md>) |
| Reporte de Análisis de Valor Ganado - EVM | [03 Reporte de Análisis de Valor Ganado - EVM V_1_0_0](<docs/04 Cierre/03 Reporte de Análisis de Valor Ganado - EVM V_1_0_0.md>) |
| Tableros de Control - Híbridos | [04 Tableros de Control - Híbridos V_1_0_0](<docs/04 Cierre/04 Tableros de Control - Híbridos V_1_0_0.md>) |
| Radiadores de Información | [05 Radiadores de Información V_1_0_0](<docs/04 Cierre/05 Radiadores de Información V_1_0_0.md>) |
| Reporte Final del Proyecto | [06 Reporte Final del Proyecto V_1_0_0](<docs/04 Cierre/06 Reporte Final del Proyecto V_1_0_0.md>) |
| Reporte Final de Lecciones Aprendidas | [07 Reporte Final de Lecciones Aprendidas V_1_0_0](<docs/04 Cierre/07 Reporte Final de Lecciones Aprendidas V_1_0_0.md>) |

## Evidencia Audiovisual y Sustentación

Los artefactos de soporte audiovisual y exposición final se alojan en `docs/05 Video proyecto/` con enlaces de retorno a este README:

| Artefacto | Documento |
|---|---|
| Guion del Video (5 min: Pitch + Demo) | [Guion del video V_1_0_0](<docs/05 Video proyecto/Guion del video V_1_0_0.md>) |
| Guion de la Sustentación (20 min + Q&A Competencias) | [Guion de la sustentación V_1_0_0](<docs/05 Video proyecto/Guion de la sustentación V_1_0_0.md>) |
| Video MP4 del proyecto | `docs/05 Video proyecto/EcoLogistica Lima - Pitch y Demo V_1_0_0.mp4` *(en producción tras la revisión final)* |

## Despliegue y CI/CD

La distribución acordada es **frontend en Vercel, backend FastAPI y PostgreSQL en Render**.
GitHub Actions comprueba calidad, integración PostgreSQL, seguridad y Green IT antes de
publicar. El CD recupera el frontend compilado por CI, despliega el mismo commit en
Render y promueve Vercel después del smoke de interfaz/API/base de datos.

La [guía de configuración y operación](.github/DEPLOYMENT.md) explica los servicios,
variables, secretos, migraciones y reintentos. El [workflow de despliegue](.github/workflows/deploy-production.yml)
está habilitado con `CD_ENABLED=true` y los destinos configurados. La página de acceso
y la conexión API/PostgreSQL se comprobaron externamente; el resultado de cada
publicación automática debe verificarse en [GitHub Actions](https://github.com/jmartinez278/Ecolog-stica_Lima/actions).

## Historial de control de cambios del README

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0.0 | 29/09/2026 | Actualización del estado del Sprint 1, distinción entre alcance implementado y objetivo del MVP, y enlaces a los cuatro entregables. |
| 1.0.1 | 29/09/2026 | Enlaces a la planificación revisada y resultado de la verificación integrada en Docker y navegador. |
| 1.0.2 | 29/09/2026 | Actualización del equipo actual a cinco integrantes y referencia al análisis retrospectivo ampliado. |
| 1.0.3 | 29/09/2026 | Ajuste de la descripción del análisis retrospectivo. |
| 1.0.4 | 29/09/2026 | Revalidación técnica del Sprint y actualización del análisis retrospectivo y la revisión. |
| 1.1.0 | 06/10/2026 | Implementación técnica de US-011 a US-015: gestión ampliada de conductores y clientes. |
| 1.2.0 | 06/10/2026 | Entregables del Sprint 2, conservación de los del Sprint 1, seguimiento del tablero Jira y distinción entre integración técnica y aceptación formal. |
| 1.2.1 | 06/10/2026 | Incorporación del informe técnico de implementación del Sprint 2. |
| 1.2.2 | 06/10/2026 | Calendario exacto de Jira, DoD como criterio único de cierre, seguimiento revisado y alcance de las verificaciones del informe técnico. |
| 1.2.3 | 06/10/2026 | Resultados locales con Docker, PostgreSQL y frontend, y estado de revisión de las cinco historias en Jira. |
| 1.2.4 | 24/10/2026 | Base técnica 1.2.4: planificación completa, evidencias y arquitectura técnica, pruebas de integridad, CI, accesibilidad y modularización de interfaz. |
| 1.3.0 | 25/10/2026 | Sprint 3: cinco informes, evidencia de calidad/seguridad/accesibilidad, alcance localhost, versiones unificadas y revisión previa. |
| 1.4.0 | 10/11/2026 | Inspección 04: optimizaciones Green IT en backend, frontend y Caddy; informes de impacto ambiental y estándares; workflow LHCI. |
| 1.4.1 | 10/11/2026 | Limpieza documental: contenido técnico de Sprint 2 consolidado en su informe de estado; retirada de evidencias Green IT superadas y presentaciones HTML repetidas, conservando todas las muestras JSON. |
| 1.4.2 | 10/11/2026 | Estado remoto de Sprint 4 actualizado; CD GitHub Actions preparado para Vercel/Render, guía de activación y artefacto frontend del mismo CI. |
| 1.4.3 | 10/11/2026 | Enlaces públicos de aplicación y API; infraestructura Vercel/Render configurada, verificación de acceso y promoción por API con equipo/proyecto explícitos. |
| 1.5.0 | 17/11/2026 | Sprint 4: badges de workflows, índice de los cuatro entregables, suite Playwright, workflows `ci.yml`/`tests.yml`/`deploy-production.yml` (reemplazan `cd.yml` y `dependency-audit.yml`), stack V_1_1_0 y estructura actualizada. |
| 1.5.1 | 29/11/2026 | Índice de los siete informes de cierre y navegación de ida y vuelta. |
| 1.5.2 | 30/11/2026 | Revisión final de cierre: índice navegable, separación explícita de alcance entregado vs. backlog Fase 2, enlaces a documentos reversionados `V_1_1_0`, corrección del apellido Chaupis y sección `docs/05 Video proyecto/`. |

---

## Licencia

Proyecto EcoLogística Lima.
