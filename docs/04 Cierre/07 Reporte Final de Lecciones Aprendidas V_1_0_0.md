[← Volver al README principal](../../README.md)

# Reporte Final de Lecciones Aprendidas (Final Lessons Learned Report)

- **Proyecto:** EcoLogística Lima — Optimizador de Rutas Sostenibles para DistriRápido S.A.C.
- **Fecha de Reunión de Cierre:** 30/11/2026 (5/5 integrantes presentes)
- **Versión:** 1.0.0

## 1. Matriz Consolidada de Aprendizajes

| Categoría de Gestión | Prácticas Efectivas (Qué mantener) | Oportunidades de Mejora (Qué evitar/ajustar) | Recomendación para Futuros Equipos |
|---|---|---|---|
| **Desempeño del Equipo** (Dinámica ágil y general) | Trabajo colaborativo con ramas por funcionalidad, Pull Requests protegidos y división clara por capas (backend, frontend, QA, DevOps, arquitectura). | Esperar al cierre para reconstruir el registro de horas y clima laboral (Mood Chart), en lugar de medirlos iteración a iteración. | Institucionalizar un check-in de 5 minutos al cierre de cada sprint para registrar horas reales y Mood Chart en un archivo versionado. |
| **Evolución y Control del Alcance** (Predictivo vs. Adaptativo) | Mantener trazabilidad estricta entre el Acta, el backlog ágil y las historias implementadas (US-001 a US-015), e incorporar el 30/11 el incremento aprobado del **Panel de indicadores y estimación de CO₂e** bajo compuerta estricta de pruebas y Lighthouse (declarando explícitamente que usa factores de emisión referenciales, no mediciones directas). | Dejar documentos base (`Acta`, `README`, `Backlog`) desactualizados tras re-enfocar el alcance del MVP frente a la metaheurística VRPTW. | Ejecutar *re-baselining* inmediato (incremento a `V_1_1_0`) en el mismo sprint en que se aprueba un ajuste de alcance y documentar las limitaciones metodológicas de toda estimación. |
| **Desempeño e Integración del Cronograma Híbrido** | Combinar hitos predictivos del Acta con ciclos cortos de 2 semanas en Scrum y una regla explícita de congelamiento antes de sustentaciones. | Cerrar sprints en Jira fuera de fecha (Sprint 1 cerrado 32 días tarde, Sprint 2 y Sprint 4 cerrados al 30/11, Sprint 5 solapado del 17–23/11) y acumular documentación y video MP4 para el último día. | Cerrar formalmente cada sprint en Jira el mismo día de su Sprint Review y reservar el 20 % del último sprint para cierre documental y audiovisual. |
| **Gestión del Presupuesto y Costos** | Estructurar el presupuesto con reserva de contingencia explícita (S/ 17 028), que permitió absorber el VAC proyectado (−S/ 15 418,67) sin exceder el techo. | Utilizar AC = PV como referencia inicial sin registrar horas ejecutadas por sprint, lo que inicialmente igualaba CPI y SPI artificialmente. | Vincular un tablero simple de horas por rol desde el Sprint 1 y recalcular EVM automáticamente mediante script (`evm.csv` → gráficos). |
| **Técnicas de Estimación** (Velocidad, duración, recursos) | Mantener criterios homogéneos de Story Points en Sprints 1–2 y verificar esfuerzo real mediante métricas de tamaño de PR. | Omitir la carga de Story Points en las tarjetas del Sprint 4 en Jira, lo que generó advertencias en el Burndown nativo. | Establecer como requisito del *Definition of Ready (DoR)* que ninguna historia ingrese a un sprint sin estimación registrada. |
| **Procesos de Aseguramiento de Calidad** | Automatizar 4 compuertas en GitHub Actions (`ci`, `tests` con PostgreSQL y Playwright ×3 navegadores, `codeql`, `green-audit`) y aplicar presupuestos Lighthouse/Green IT (−91,34 % bytes), lo cual detectó y permitió corregir de inmediato un desplazamiento de layout (CLS 0,16 → ≤ 0,02) al ubicar el panel de indicadores debajo de los módulos. | Descubrir tarde incompatibilidades de plataforma: Firefox en Windows falló sin VC++ (`msvcp140_1.dll`) y el arranque en frío de Render (38 s) exponía HTTP 503 crudos. | Ejecutar la matriz multi-navegador y presupuestos Web Vitals en CI desde el Sprint 1, incluir manejo amigable de errores HTTP y validar requisitos locales de Windows en el README. |
| **Involucramiento de Interesados (Stakeholders)** | Preparar demostraciones funcionales en entorno público real (Vercel/Render), instrumentar evaluación SUS reproducible (`scripts/sus_score.py`) y validar cambios de stack con el docente. | Postergar la recolección de respuestas SUS y actas formales de aceptación hasta el cierre del proyecto. | Recolectar retroalimentación y firma/registro de aceptación del PO al finalizar cada Sprint Review. |
| **Gestión de Riesgos, Incidentes e Impedimentos** | Resolver incidentes con causas raíz documentadas: migración de promoción Vercel a API `/v10/projects/.../promote/...` tras fallo de identidad CLI, y redacción automática (`redact.mjs`) para evitar fugas de contraseñas en reportes Lighthouse. | Subestimar riesgos operativos de capas gratuitas cloud (arranque en frío de 38 s y caducidad de PostgreSQL en Render a 30 días). | Incorporar una sección obligatoria de "Riesgos de Infraestructura y Transición" desde el Sprint 2, con scripts de respaldo `pg_dump` y sondeos de salud. |

## 2. Conclusiones de la Retrospectiva de Cierre

En la reunión de cierre del **30/11/2026** (con la participación de Marco Jhair Martinez Llanos, Jhon Robert Paitan Montes, Luis Antony Gonzalo Guerrero, Rodrigo Vladimir Arce Curi y Piero Pool Chaupis Leguía), el equipo concluyó que la arquitectura modular (React/TypeScript + FastAPI/PostgreSQL) y la automatización CI/CD + Green IT fueron los factores decisivos para entregar un producto verificable, seguro y ecoeficiente.

Los tres aprendizajes rectores que el equipo transfiere a la siguiente fase evolutiva (US-016 a US-023: motor VRPTW, mapas Leaflet y optimización dinámica) son:
1. **Automatizar temprano ahorra retrabajo al cierre:** tener pruebas PostgreSQL, Playwright y auditoría Green IT en GitHub Actions permitió detectar y corregir regresiones antes de llegar a producción.
2. **La gestión híbrida exige datos vivos, no reconstruidos:** llevar al día Jira (Story Points y transiciones), partes de horas y Mood Chart en cada sprint garantiza indicadores EVM y radiadores confiables sin esfuerzo extraordinario al final.
3. **Sostenibilidad y operación real van de la mano:** optimizar el peso de la aplicación (−91,34 % transferencia) no solo reduce la huella estimada de CO₂e (SWDM v4), sino que mejora directamente la velocidad y usabilidad en conexiones móviles reales de Lima Este.

**Referencias:** [Retrospectiva Sprint 4](../03%20Inplementación/Sprint%204/02%20Retrospectiva%20del%20Sprint%20V_1_0_0.md) · [ECO-78](https://jhonpaitanrcm.atlassian.net/browse/ECO-78) · [Informe Green IT](../03%20Implementación/reduccion%20del%20impacto%20ambiental/01%20Informe%20de%20reduccion%20del%20impacto%20ambiental%20V_1_0_0.md)

---

## Historial de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 1.0.0 | 29/11/2026 | Equipo EcoLogística Lima | Versión inicial con matriz general de aprendizajes. |
| 1.0.0 (rev. 2) | 30/11/2026 | Equipo EcoLogística Lima | Enriquecimiento con evidencias concretas del proyecto (Firefox VC++, Render 38 s y 30 días, Vercel API, Green IT, estimaciones S4) y conclusiones de la reunión de cierre del 30/11/2026. |
| 1.0.0 (rev. 3) | 30/11/2026 | Equipo EcoLogística Lima | Registro del incremento aprobado Panel de indicadores/CO₂e (con su limitación metodológica y corrección CLS 0,16 → ≤ 0,02) y lecciones sobre cierre oportuno de sprints en Jira. |
