[← Volver al README principal](../../README.md)

# Tableros de Control Híbridos (Hybrid Dashboards)

**Proyecto:** EcoLogística Lima · **Frecuencia de actualización:** por corte de reporte y después de cada revisión de sprint · **Versión:** 1.0.0

## 1. Justificación de Métricas (Principio Less is More)

- **Docente y dirección:** alcance entregado, estado de cierre y diferencia PV–EV.
- **Responsable de aceptación:** evidencia de funcionamiento y decisiones pendientes.
- **Equipo:** actividad finalizada, trabajo restante y disponibilidad de las evidencias.
- **Criterio:** usar métricas con corte y fuente identificables. Los indicadores financieros usan el costo de referencia descrito en el reporte EVM.

## 2. Tabla Semáforo (RAG Chart) por Componente

| Componente / Entregable | Enfoque | Estado | Observación / Umbral |
|---|---|---|---|
| Incremento técnico 1.5.0 | Adaptativo | 🟢 Verde | Flujos operativos verificados y pruebas aprobadas. |
| Aceptación de US-001 a US-015 | Adaptativo | 🟡 Ámbar | Verificación técnica disponible, con decisiones formales por historia pendientes de acreditar. |
| Cronograma EVM | Predictivo | 🟡 Ámbar | SPI 0,90. Verde si SPI ≥ 1, ámbar entre 0,90 y menos de 1, rojo por debajo de 0,90. |
| Costo ejecutado | Predictivo | 🟡 Ámbar | Disponible una referencia presupuestaria. Falta conciliar horas y desembolsos. |
| Documentación y cierre | Híbrido | 🟡 Ámbar | Las diez tareas estaban en curso al 29/11. Verde con evidencia de entrega y revisión. |

## 3. Gráficos de Desempeño Predictivo y Ágil

### 3.1 Tendencias de variación y valor ganado

```mermaid
xychart-beta
    title "PV y EV acumulados (soles)"
    x-axis ["17 nov", "30 nov"]
    y-axis "Soles" 0 --> 160000
    line [99330, 141900]
    line [99330, 127710]
```

La primera línea corresponde a PV y la segunda a EV. El desfase acumulado pasa de S/ 0 a S/ 14 190.

### 3.2 Flujo acumulado

| Corte | Por hacer | En curso | QA | Finalizadas | Total comparable |
|---|---:|---:|---:|---:|---:|
| 17/11 | 8 | 0 | 8 | 6 | 22 |
| 29/11 | 0 | 0 | 0 | 22 | 22 |

![Flujo acumulado de las actividades comparables del Sprint 4](./flujo-acumulado-sprint-4.png)

Al 17/11 había 8 tarjetas en QA y 8 por hacer. Al 29/11 las 22 comparables figuraban finalizadas. Las áreas unen los dos cortes para facilitar su comparación. No hay observaciones diarias entre ambos cortes.

### 3.3 Relación costo-cronograma (SPI frente a CPI con tamaño CSI)

| Burbuja | SPI (X) | CPI (Y) | CSI (SPI × CPI, tamaño) |
|---|---:|---:|---:|
| 17/11 | 1,00 | 1,00 | 1,00 |
| 30/11 | 0,90 | 0,90 | 0,81 |

![Burbujas de SPI y CPI con área proporcional al CSI](./burbujas-spi-cpi-csi.png)

La caída del SPI de 1,00 a 0,90 refleja la brecha entre valor planificado y valor ganado. El CPI sigue la misma trayectoria porque usa AC de referencia igual a PV. El área de cada burbuja es proporcional a su CSI.

### 3.4 Medidores de estado / gráficos de barras

```mermaid
xychart-beta
    title "Estado al cierre como porcentaje del BAC"
    x-axis ["Planificado", "Ganado", "Costo de referencia"]
    y-axis "Porcentaje" 0 --> 100
    bar [89.29, 80.36, 89.29]
```

El valor ganado reconocido representa el 80,36 % del BAC. El presupuesto calendarizado representa el 89,29 %.

[Tablero ECO](https://jhonpaitanrcm.atlassian.net/jira/software/c/projects/ECO/boards/2/backlog) · [Pruebas de CI](https://github.com/jmartinez278/Ecolog-stica_Lima/actions/runs/44182964540)
