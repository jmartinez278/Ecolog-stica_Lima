[← Volver al README principal](../../README.md)

# Tableros de Control Híbridos (Hybrid Dashboards)

- **Proyecto:** EcoLogística Lima — Optimizador de Rutas Sostenibles para DistriRápido S.A.C.
- **Frecuencia de Actualización:** al cierre de cada sprint (semanal/quincenal) y en el corte final de cierre (30/11/2026)
- **Versión:** 1.0.0

> **Nota metodológica.** El costo real (AC), las horas y el Mood Chart corresponden a un **escenario simulado** construido por el equipo al cierre, coherente con el presupuesto (también simulado, tasa S/ 3,75/USD) y con la evolución observada en Jira y GitHub. No proviene de partes de horas ni encuestas registradas durante la ejecución. Lección aprendida: registrar horas y ánimo en cada sprint.

## 1. Justificación de Métricas (Principio *Less is More*)

- **Necesidades de los interesados:**
  - **Equipo docente / Gerencia (DistriRápido S.A.C.):** visibilidad ejecutiva en una sola pantalla del cumplimiento de alcance, desviación costo–cronograma (SPI/CPI/CSI), calidad verificada e impacto ambiental (Green IT).
  - **Product Owner / Operaciones:** estado de aceptación de historias US-001 a US-015, disponibilidad del entorno productivo y satisfacción de usabilidad (SUS).
  - **Equipo de desarrollo:** flujo de trabajo (cuellos de botella en QA), pruebas automatizadas y salud del pipeline CI/CD.
- **Criterios de selección de KPIs:** se priorizan 6 indicadores accionables con umbral explícito (RAG) y fuente reproducible (`datos/evm.csv`, GitHub Actions, Jira y `sus_simulado.json`), evitando tableros saturados y combinando métricas **predictivas** (EVM, hitos) con **adaptativas** (flujo acumulado, entregas por sprint, calidad continua).

## 2. Tabla Semáforo (RAG Chart) por Componente

**Umbrales explícitos:** 🟢 **Verde** (SPI/CPI ≥ 0,95; pruebas 100 % en verde; entregable aceptado) · 🟡 **Ámbar** (SPI/CPI entre 0,85 y 0,94; desviación controlada dentro de reserva) · 🔴 **Rojo** (SPI/CPI < 0,85; fallo crítico en producción o bloqueante sin mitigación).

| Componente / Entregable | Enfoque | Estado | Observación / Umbral |
|---|---|---|---|
| Plataforma operativa v1.5.0 (US-001–US-015) | Adaptativo | 🟢 Verde | 100 % implementado, desplegado en Vercel/Render y aceptado por el PO el 30/11/2026. |
| Calidad, Seguridad y Green IT | Híbrido | 🟢 Verde | Pruebas backend/frontend/E2E en verde, Lighthouse 100, −91,34 % bytes/sesión, SUS = 74,2 (Grado B). |
| Cronograma EVM acumulado | Predictivo | 🟡 Ámbar | **SPI = 0,9000** (umbral ámbar 0,85–0,94). Brecha localizada únicamente en el paquete de cierre del 30/11. |
| Costo EVM acumulado (simulado) | Predictivo | 🟡 Ámbar | **CPI = 0,9116** (umbral ámbar 0,85–0,94). EAC₁ = S/ 174 346,67; VAC (−S/ 15 418,67) cubierto por reserva de S/ 17 028. |
| Índice combinado CSI (SPI × CPI) | Predictivo | 🔴 Rojo* | **CSI = 0,8204** (< 0,85) debido al efecto simultáneo de cierre pendiente (0/100) y CPI típico; vuelve a 0,91 al cerrar paquete. |
| Documentación y Cierre (docs/04 y 05) | Híbrido | 🟢 Verde | 7 informes actualizados sin marcadores pendientes, documentos base reversionados a `V_1_1_0` y carpeta `docs/05 Video proyecto/` preparada para el MP4. |

## 3. Gráficos de Desempeño Predictivo y Ágil

### 3.1 Tendencias de Variación y Valor Ganado (Líneas)

![Gráfico EVM — Curva S PV, EV y AC](./evm-tendencia.png)

- **Interpretación:** PV y EV coinciden exactamente desde Sprint 1 hasta Sprint 4 (SPI = 1,0000), evidenciando entrega técnica sostenida. La curva AC (simulada) corre ligeramente por encima de EV por complejidad de integración y CI/CD, manteniéndose controlada debajo del BAC (S/ 158 928). En el cierre del 30/11 se abre la brecha puntual de S/ 14 190 en EV hasta completar la evidencia audiovisual.

### 3.2 Flujo Acumulado / Áreas Apiladas

| Corte | Por hacer | En curso | QA | Finalizadas | Total comparable |
|---|---:|---:|---:|---:|---:|
| 17/11/2026 | 8 | 0 | 8 | 6 | 22 |
| 29/11/2026 | 0 | 0 | 0 | 22 | 22 |

![Flujo Acumulado Sprint 4](./flujo-acumulado-sprint-4.png)

- **Interpretación:** el 17/11 se detectó una acumulación de 8 tarjetas en columna QA (36 % del lote comparable), señalando un cuello de botella de validación. Al automatizar el pipeline de pruebas en GitHub Actions y priorizar el cierre de QA, las 22 tarjetas comparables pasaron a `Finalizadas` al 29/11 sin trabajo residual bloqueado.

### 3.3 Relación Costo–Cronograma (SPI vs. CPI con tamaño CSI)

| Corte (fecha Jira) | SPI (X) | CPI (Y) | CSI (SPI × CPI, tamaño) | Lectura |
|---|---:|---:|---:|---|
| Sprint 1 (23/09) | 1,0000 | 0,9214 | 0,9214 | Arranque con curva de aprendizaje |
| Sprint 2 (07/10) | 1,0000 | 0,9336 | 0,9336 | Recuperación parcial de eficiencia |
| Sprint 3 (08/11) | 1,0000 | 0,9710 | 0,9710 | Mejor eficiencia de costo del proyecto (corte previo 17/11) |
| Sprint 4 (23/11) | 1,0000 | 0,9538 | 0,9538 | Esfuerzo adicional CI/CD y Green IT |
| Cierre (30/11) | 0,9000 | 0,9116 | 0,8204 | Desplazamiento puntual por paquete de cierre |

![Gráfico de Burbujas SPI vs CPI con tamaño CSI](./burbujas-spi-cpi-csi.png)

- **Interpretación:** a diferencia de un modelo donde AC = PV, el gráfico muestra una trayectoria real diferenciada: durante los Sprints 1–4 el proyecto operó sobre la línea `SPI = 1,00` mejorando su CPI hasta `0,9710` en Sprint 3. En el corte final la burbuja se contrae (`CSI = 0,8204`) por el reconocimiento 0/100 del paquete de cierre.

### 3.4 Medidores de Estado (Gauges) y Gráficos de Barras

![Medidores SPI, CPI, CSI y Barras de Avance sobre BAC](./gauges-spi-cpi.png)

- **Interpretación:** los medidores sintetizan el estado ejecutivo al 30/11: **SPI = 0,9000** y **CPI = 0,9116** se ubican en zona Ámbar controlada, mientras que las barras confirman un avance planificado de **89,29 %**, valor ganado de **80,36 %** y gasto acumulado de **88,15 %** respecto al BAC de S/ 158 928.

**Referencias:** [Datos EVM CSV](./datos/evm.csv) · [Script reproducible](../../scripts/cierre/graficos.py) · [Tablero Jira ECO](https://jhonpaitanrcm.atlassian.net/jira/software/c/projects/ECO/boards/2/backlog)

---

## Historial de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 1.0.0 | 29/11/2026 | Equipo EcoLogística Lima | Versión inicial con gráficos Mermaid y AC igual a PV. |
| 1.0.0 (rev. 2) | 30/11/2026 | Equipo EcoLogística Lima | Gráficos PNG reproducibles generados desde CSV (Curva S, Burbujas 5 cortes, Gauges SPI/CPI/CSI), umbrales RAG explícitos y datos simulados declarados. |
| 1.0.0 (rev. 3) | 30/11/2026 | Equipo EcoLogística Lima | Alineación de fechas de cortes con Jira (S1 23/09, S2 07/10, S3 08/11, S4 23/11, Cierre 30/11) y regeneración de gráficos PNG desde `evm.csv`. |
