[← Volver al README principal](../../README.md)

# Reporte de Análisis de Valor Ganado - EVM (Earned Value Analysis Report)

**Proyecto:** EcoLogística Lima · **BAC:** S/ 158 928 · **Estado general:** brecha de S/ 14 190 en trabajo reconocido al cierre · **Versión:** 1.0.0

## 1. Métricas de Desempeño EVM

| Métrica / Indicador | Periodo actual 18–30/11 | Acumulado periodo actual 30/11 | Acumulado periodo anterior 17/11 |
|---|---:|---:|---:|
| Valor Planificado (PV) | S/ 42 570 | S/ 141 900 | S/ 99 330 |
| Valor Ganado (EV) | S/ 28 380 | S/ 127 710 | S/ 99 330 |
| AC — costo de referencia presupuestario | S/ 42 570 | S/ 141 900 | S/ 99 330 |
| Variación del Cronograma (SV = EV − PV) | −S/ 14 190 | −S/ 14 190 | S/ 0 |
| Variación del Costo (CV = EV − AC) | −S/ 14 190 | −S/ 14 190 | S/ 0 |
| Índice de Desempeño del Cronograma (SPI = EV / PV) | 0,67 | 0,90 | 1,00 |
| Índice de Desempeño del Costo (CPI = EV / AC) | 0,67 | 0,90 | 1,00 |

El BAC incluye S/ 17 028 de contingencia. Se distribuyeron S/ 141 900 por hitos con pesos de referencia de 15 %, 30 %, 25 %, 20 % y 10 %. El EV aplica reconocimiento técnico 0/100 por paquete. El AC de referencia usa PV de cada corte. Falta un registro de horas valorizadas o desembolsos para medir el costo ejecutado. El último estado de Jira observado corresponde al 29/11.

## 2. Porcentajes de Avance Acumulado (Respecto al BAC)

| Indicador | Cálculo | Resultado |
|---|---|---:|
| Porcentaje planificado | PV / BAC | 89,29 % |
| Porcentaje ganado | EV / BAC | 80,36 % |
| Porcentaje gastado según la referencia presupuestaria | AC de referencia / BAC | 89,29 % |

## 3. Análisis de Desviaciones

- **Cronograma:** al último estado disponible, el paquete de documentación y cierre seguía en curso. Su valor presupuestado explica el SV de −S/ 14 190. El SPI de 0,90 indica que el valor reconocido equivale al 90 % del valor planificado.
- **Costo:** CV y CPI tienen el mismo valor que SV y SPI porque se tomó el PV como referencia de costo. Esta relación surge de la base de cálculo y deja pendiente la conciliación de horas, gastos y uso de contingencia.

## 4. Estimaciones a la Conclusión (EAC)

| Fórmula | Resultado |
|---|---:|
| BAC / CPI | S/ 176 586,67 |
| BAC / (CPI × SPI) | S/ 196 207,41 |
| AC + [(BAC − EV) / (CPI × SPI)] | S/ 180 440,74 |

**EAC seleccionado: S/ 176 586,67.** Se usa BAC / CPI porque el CPI y el SPI reflejan la misma brecha al utilizar el presupuesto calendarizado como referencia de costo. Aplicar ambos índices incorporaría esa brecha dos veces.

[Presupuesto](https://github.com/jmartinez278/Ecolog-stica_Lima/blob/74110bb/docs/02%20Planificaci%C3%B3n/04%20Presupuesto%20del%20proyecto%20V_1_0_0.md) · [Tablero ECO](https://jhonpaitanrcm.atlassian.net/jira/software/c/projects/ECO/boards/2/backlog)
