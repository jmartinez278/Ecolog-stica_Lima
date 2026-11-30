[← Volver al README principal](../../README.md)

# Radiadores de Información (Information Radiators)

**Proyecto:** EcoLogística Lima · **Marco ágil utilizado:** Scrum, dentro de una gestión híbrida · **Versión:** 1.0.0

## 1. Burndown Chart (Trabajo Restante)

![Burndown del Sprint 4](./burndown-sprint-4.png)

Quedaban 16 de 22 actividades al 17/11 y 0 al 29/11. La referencia ideal termina el 23/11, fecha programada. Los cortes observados permiten medir una disminución de 16 actividades. El ritmo diario carece de evidencia. Jira muestra una gráfica nativa en puntos con advertencia de estimaciones faltantes.

## 2. Burnup Chart (Trabajo Completado y Cambios de Alcance)

![Burnup del Sprint 4](./burnup-sprint-4.png)

Las actividades finalizadas aumentaron de 6 a 22 en el conjunto comparable. Se excluyó ECO-54 porque no figura en la revisión al 17/11. La referencia de 22 tarjetas permite comparar los cortes y el historial disponible deja sin acreditar los cambios intermedios de alcance.

## 3. Task Board / Tablero Kanban

![Tablero activo del Sprint 4](./jira-tablero-sprint-4.jpg)

El 17/11 se documentaron ocho tarjetas comparables en QA. El 29/11 el tablero completo mostraba 23 tarjetas en Done y cero en las demás columnas. La concentración en QA del primer corte orienta la revisión del flujo. El tiempo de espera por tarjeta requiere su historial de transiciones.

## 4. Mood Chart (Estado de Ánimo del Equipo)

| Integrante / Rol | Sprint 1 | Sprint 2 | Sprint 3 | Sprint final |
|---|---|---|---|---|
| Integrante 1 | Sin registro | Sin registro | Sin registro | Pendiente de respuesta |
| Integrante 2 | Sin registro | Sin registro | Sin registro | Pendiente de respuesta |
| Integrante 3 | Sin registro | Sin registro | Sin registro | Pendiente de respuesta |

**Pregunta de recogida.** ¿Cómo valoras el clima de trabajo durante el cierre del proyecto? Responde del 1 (muy negativo) al 5 (muy positivo). Puedes indicar brevemente qué influyó en tu valoración.

Registrar código del participante, sprint o periodo evaluado, fecha de respuesta, valoración y comentario opcional. Una valoración sobre un sprint pasado se identificará como retrospectiva.

**Interpretación del clima laboral.** Al corte de las fuentes consultadas hay 0 respuestas documentadas de los 3 integrantes. La cobertura es 0/3. El promedio y la distribución se calcularán con las respuestas recibidas.

## 5. Tableros de Retrospectiva

![Tarea de retrospectiva ECO-78](./jira-eco78-retrospectiva.jpg)

**Lo que funcionó bien.** El equipo documentó verificaciones reproducibles, validación con PostgreSQL y automatización en GitHub Actions.

**Oportunidades de mejora.** Mantener los tickets al día, verificar compatibilidad con Windows y documentar decisiones de aceptación.

**Acciones implementadas.** La suite de CI incluye pruebas sobre PostgreSQL y los cambios de mensajes de red quedaron cubiertos por pruebas. Las acciones de revisión de pares y seguimiento formal figuran como propuestas en la retrospectiva. La captura acredita el estado de la tarea ECO-78. El tablero y los acuerdos de la reunión quedan por acreditar.

### Propuestas de retrospectiva para confirmar en la reunión de cierre

**Fecha prevista:** 30/11/2026. Registrar la fecha efectiva, asistentes y responsable de validar el acta al confirmar los acuerdos.

| Acción propuesta | Estado de confirmación | Responsable y plazo | Evidencia esperada |
|---|---|---|---|
| Registrar la aceptación por historia al cierre de la revisión. | Pendiente de confirmar. | Por acordar en la reunión. | Acta o decisión enlazada a cada historia. |
| Actualizar Jira tras completar cada tarea y vincular el PR correspondiente. | Pendiente de confirmar. | Por acordar en la reunión. | Tickets con estado actualizado y PR enlazado. |
| Registrar una revisión independiente antes de fusionar cambios a main. | Pendiente de confirmar. | Por acordar en la reunión. | Aprobación visible en el PR. |

[Retrospectiva versionada](https://github.com/jmartinez278/Ecolog-stica_Lima/blob/74110bb/docs/03%20Inplementaci%C3%B3n/Sprint%204/02%20Retrospectiva%20del%20Sprint%20V_1_0_0.md) · [ECO-78](https://jhonpaitanrcm.atlassian.net/browse/ECO-78)
