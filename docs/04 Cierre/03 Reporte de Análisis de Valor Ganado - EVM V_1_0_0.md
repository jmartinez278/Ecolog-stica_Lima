[← Volver al README principal](../../README.md)

# Reporte de Análisis de Valor Ganado - EVM (Earned Value Analysis Report)

- **Proyecto:** EcoLogística Lima — Optimizador de Rutas Sostenibles para DistriRápido S.A.C.
- **Presupuesto hasta la Conclusión (BAC):** S/ 158 928 (S/ 141 900 trabajo base + S/ 17 028 reserva de contingencia)
- **Estado General:** 🟡 Ámbar — SPI = 0,9000 · CPI = 0,9116 · CSI = 0,8204 (desviación de costo absorbible dentro de la reserva de contingencia)
- **Fecha de Corte:** 30/11/2026
- **Versión:** 1.0.0

> **Nota metodológica.** El costo real (AC), las horas y el Mood Chart corresponden a un **escenario simulado** construido por el equipo al cierre, coherente con el presupuesto (también simulado, tasa S/ 3,75/USD) y con la evolución observada en Jira y GitHub. No proviene de partes de horas ni encuestas registradas durante la ejecución. Lección aprendida: registrar horas y ánimo en cada sprint. Todos los cálculos y gráficos son reproducibles desde [`datos/evm.csv`](./datos/evm.csv) y [`scripts/cierre/graficos.py`](../../scripts/cierre/graficos.py).

## 1. Métricas de Desempeño EVM

### 1.1 Resumen comparativo (formato oficial de corte)

> **Aclaración de corte:** la columna **Acumulado Periodo Anterior (17/11)** corresponde al **acumulado al cierre del Sprint 3** (fin planificado en Jira: `08/11/2026`, consolidado en el corte previo del `17/11/2026`).

| Métrica / Indicador | Periodo Actual (18–30/11) | Acumulado Periodo Actual (30/11) | Acumulado Periodo Anterior (17/11 — cierre S3) |
|---|---:|---:|---:|
| **Valor Planificado (PV)** | S/ 42 570 | S/ 141 900 | S/ 99 330 |
| **Valor Ganado (EV)** | S/ 28 380 | S/ 127 710 | S/ 99 330 |
| **Costo Real (AC — simulado)** | S/ 37 800 | S/ 140 100 | S/ 102 300 |
| **Variación del Cronograma (SV = EV − PV)** | −S/ 14 190 | −S/ 14 190 | S/ 0 |
| **Variación del Costo (CV = EV − AC)** | −S/ 9 420 | −S/ 12 390 | −S/ 2 970 |
| **Índice de Desempeño del Cronograma (SPI = EV / PV)** | 0,6667 | 0,9000 | 1,0000 |
| **Índice de Desempeño del Costo (CPI = EV / AC)** | 0,7508 | 0,9116 | 0,9710 |
| **Índice Costo–Cronograma (CSI = SPI × CPI)** | 0,5005 | 0,8204 | 0,9710 |

### 1.2 Serie histórica completa por corte (Sprint 1 → Cierre)

Los S/ 141 900 de línea base de trabajo se distribuyen en hitos de **15 %, 30 %, 25 %, 20 % y 10 %**, con reconocimiento de EV bajo criterio **0/100** por paquete completado.

| Corte (fecha Jira) | PV per. (S/) | EV per. (S/) | AC per. (S/) | PV acum. (S/) | EV acum. (S/) | AC acum. (S/) | SV (S/) | CV (S/) | SPI | CPI | CSI |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sprint 1 (23/09) | 21 285 | 21 285 | 23 100 | 21 285 | 21 285 | 23 100 | 0 | −1 815 | 1,0000 | 0,9214 | 0,9214 |
| Sprint 2 (07/10) | 42 570 | 42 570 | 45 300 | 63 855 | 63 855 | 68 400 | 0 | −4 545 | 1,0000 | 0,9336 | 0,9336 |
| Sprint 3 (08/11)* | 35 475 | 35 475 | 33 900 | 99 330 | 99 330 | 102 300 | 0 | −2 970 | 1,0000 | 0,9710 | 0,9710 |
| Sprint 4 (23/11) | 28 380 | 28 380 | 31 600 | 127 710 | 127 710 | 133 900 | 0 | −6 190 | 1,0000 | 0,9538 | 0,9538 |
| Cierre (30/11) | 14 190 | 0 | 6 200 | 141 900 | 127 710 | 140 100 | −14 190 | −12 390 | 0,9000 | 0,9116 | 0,8204 |

*\*El acumulado al cierre del Sprint 3 (08/11 en Jira) corresponde a la columna "Acumulado Periodo Anterior (17/11)" de la tabla 1.1.*

![Curva S de Valor Ganado](./evm-tendencia.png)

### 1.3 Desglose de esfuerzo en horas (escenario simulado)

Tarifa mixta de RR. HH. derivada del presupuesto (`USD 35 500 / 1 360 h × S/ 3,75 = S/ 97,89/h`). El AC acumulado de S/ 140 100 equivale a **1 431,2 horas simuladas** distribuidas entre los 5 integrantes:

| Integrante | Rol | Horas simuladas | Participación | Costo equiv. (S/) |
|---|---|---:|---:|---:|
| Marco Jhair Martinez Llanos | Director de Proyecto / Product Owner | 295,0 h | 20,6 % | 28 878 |
| Jhon Robert Paitan Montes | Backend / DevOps / CI-CD | 310,0 h | 21,7 % | 30 346 |
| Luis Antony Gonzalo Guerrero | Frontend / UX / Accesibilidad | 290,0 h | 20,3 % | 28 388 |
| Rodrigo Vladimir Arce Curi | QA / E2E Playwright / Seguridad | 275,0 h | 19,2 % | 26 920 |
| Piero Pool Chaupis Leguía | Arquitectura / Datos / Green IT | 261,2 h | 18,2 % | 25 568 |
| **Total equipo** | **5 integrantes** | **1 431,2 h** | **100,0 %** | **140 100** |

## 2. Porcentajes de Avance Acumulado (Respecto al BAC = S/ 158 928)

- **Porcentaje Planificado (PV / BAC):** `141 900 / 158 928` = **89,29 %**
- **Porcentaje Ganado (EV / BAC):** `127 710 / 158 928` = **80,36 %**
- **Porcentaje Gastado (AC / BAC):** `140 100 / 158 928` = **88,15 %**

## 3. Análisis de Desviaciones

- **Causa raíz de la variación del cronograma:** el paquete de cierre (documentación final y video MP4, valuado en S/ 14 190) se encuentra en ejecución el día de corte (30/11), por lo que bajo la regla 0/100 aún no suma EV. Los cuatro sprints de desarrollo completaron el 100 % de su PV.
- **Impacto en el cronograma:** SV de **−S/ 14 190** y SPI de **0,9000** (se ha reconocido el 90 % del trabajo planificado). No compromete la fecha límite de sustentación al quedar concentrado en el paquete de cierre del mismo día.
- **Causa raíz de la variación del costo:** desviación típica y persistente en cuatro de cinco cortes: curva de aprendizaje FastAPI/Docker (S1: −S/ 1 815), retrabajo de integración y paginación (S2: −S/ 2 730), eficiencia por reutilización en S3 (+S/ 1 575), sobrecosto por CI/CD Vercel/Render, E2E multi-navegador y auditoría Green IT (S4: −S/ 3 220), y esfuerzo de cierre documental en curso.
- **Impacto en el presupuesto:** CV acumulado de **−S/ 12 390** (CPI = 0,9116: se obtiene S/ 0,91 de valor por cada sol invertido). El sobrecosto proyectado a la conclusión requiere utilizar parte de la reserva de contingencia de S/ 17 028.

## 4. Estimaciones a la Conclusión (EAC) y Métricas Complementarias

| Indicador / Fórmula | Cálculo exacto | Resultado |
|---|---|---:|
| **Fórmula 1 (`EAC₁ = BAC / CPI`)** | `158 928 / (127 710 / 140 100)` | **S/ 174 346,67** |
| **Fórmula 2 (`EAC₂ = BAC / (CPI × SPI)`)** | `158 928 / (0,911563 × 0,9000)` | **S/ 193 718,52** |
| **Fórmula 3 (`EAC₃ = AC + [(BAC − EV) / (CPI × SPI)]`)** | `140 100 + [(158 928 − 127 710) / 0,820407]` | **S/ 178 151,85** |
| **ETC (Estimación hasta la Conclusión = EAC₁ − AC)** | `174 346,67 − 140 100,00` | **S/ 34 246,67** |
| **VAC (Variación a la Conclusión = BAC − EAC₁)** | `158 928,00 − 174 346,67` | **−S/ 15 418,67** |
| **TCPI(BAC) = `(BAC − EV) / (BAC − AC)`** | `(158 928 − 127 710) / (158 928 − 140 100)` | **1,658** |

- **EAC Seleccionado, Justificación y Explicación:** se selecciona **EAC₁ = S/ 174 346,67 (`BAC / CPI`)**.
  - **Justificación técnica:** la variación de costo es **típica** (CPI < 1 en los cinco cortes, oscilando entre 0,91 y 0,97), mientras que la desviación de cronograma (SPI = 0,9000) es **puntual** y se concentra en un único paquete (Cierre) que no arrastra al resto del proyecto. Aplicar `CPI × SPI` (Fórmulas 2 o 3) penalizaría doblemente la brecha de cierre.
  - **Viabilidad financiera:** el **VAC de −S/ 15 418,67** cabe íntegramente dentro de la reserva de contingencia de **S/ 17 028**, dejando un saldo remanente de **S/ 1 609,33**. El **TCPI(BAC) = 1,658** demuestra cuantitativamente que alcanzar el BAC original sin recurrir a contingencia ya no es viable, validando el uso controlado de la reserva.

**Referencias:** [Presupuesto V_1_1_0](../02%20Planificación/04%20Presupuesto%20del%20proyecto%20V_1_1_0.md) · [Datos EVM CSV](./datos/evm.csv) · [Script de gráficos](../../scripts/cierre/graficos.py)

---

## Historial de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 1.0.0 | 29/11/2026 | Equipo EcoLogística Lima | Emisión inicial usando AC de referencia igual a PV. |
| 1.0.0 (rev. 2) | 30/11/2026 | Equipo EcoLogística Lima | Recálculo completo con AC simulado declarado en 5 cortes, desglose de horas por integrante, ETC/VAC/TCPI, curva S PNG y justificación EAC₁. |
| 1.0.0 (rev. 3) | 30/11/2026 | Equipo EcoLogística Lima | Alineación exacta de fechas con Jira (`evm.csv` y gráficos regenerados) y aclaración explícita de que el acumulado anterior (17/11) corresponde al cierre del Sprint 3 (08/11). |
