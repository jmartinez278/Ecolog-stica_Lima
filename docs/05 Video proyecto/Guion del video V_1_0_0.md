[← Volver al README principal](../../README.md)

# Guion del Video — EcoLogística Lima (Pitch y Demostración Funcional)

- **Proyecto:** EcoLogística Lima — Plataforma de Logística Sostenible de Última Milla (DistriRápido S.A.C.)
- **Archivo objetivo:** `docs/05 Video proyecto/EcoLogistica Lima - Pitch y Demo V_1_0_0.mp4`
- **Duración objetivo:** **5 minutos exactos (285–315 segundos)** — nivel Sobresaliente (±15 s)
- **Especificaciones técnicas:** 1920×1080 (HD), 30 fps, H.264/AAC (`-crf 26`, objetivo < 50 MB), audio claro con un solo narrador.
- **Regla de seguridad:** no mostrar contraseñas en texto plano, tokens JWT ni datos personales reales durante la grabación.
- **Versión:** 1.0.0 · **Fecha:** 30/11/2026

---

## Preparación previa a grabar (2 minutos antes)

1. Precalentar la API de producción para evitar arranque en frío (38 s):
   ```bash
   curl -s https://ecologistica-lima-api-ktea.onrender.com/health
   ```
2. Abrir `https://ecologistica-lima.vercel.app` en ventana incógnito limpia (zoom 100 %, sin barra de marcadores).
3. Tener una pestaña secundaria en `https://github.com/jmartinez278/Ecolog-stica_Lima/actions` lista para los últimos 20 segundos.

---

## Segmento 1 — Elevator Pitch (0:00 – 1:00 | 60 segundos)

| Tiempo | En pantalla | Locución (leer con ritmo pausado y claro) |
|---|---|---|
| **0:00 – 0:15** | Portada / Pantalla de acceso de EcoLogística Lima (`https://ecologistica-lima.vercel.app`) | *"En Lima Este, operadores de última milla como DistriRápido S.A.C. realizan más de 250 entregas diarias enfrentando congestión severa, un 22 % de retrasos en ventanas horarias, sobrecostos de combustible del 35 % y 3,5 toneladas mensuales de CO₂."* |
| **0:15 – 0:35** | Transición rápida al Panel de Inicio autenticado | *"Para resolverlo creamos **EcoLogística Lima**: una plataforma web full-stack desarrollada en React, TypeScript, FastAPI y PostgreSQL, diseñada bajo estándares ISO 25010, OWASP Top 10 y WCAG 2.1 AA, que centraliza flota, conductores, clientes, pedidos e indicadores de operación y sostenibilidad."* |
| **0:35 – 0:50** | Vista rápida de métricas Green IT / Lighthouse 100 | *"Nuestra propuesta de valor combina eficiencia operativa y ecoeficiencia digital real: aplicamos prácticas de Green IT que redujeron la transferencia por sesión de **1 011 683 bytes a 87 589 bytes (−91,34 %)**, alcanzando **Lighthouse 100** y reduciendo la huella estimada bajo SWDM v4 de 0,15 a 0,013 gramos de CO₂e por sesión."* |
| **0:50 – 1:00** | Cierre de pitch sobre la interfaz | *"EcoLogística Lima está dirigido a operadores logísticos urbanos y pymes de distribución que buscan controlar su flota y avanzar hacia operaciones cero carbono neto. Veamos la plataforma funcionando en producción."* |

---

## Segmento 2 — Demostración Funcional Continua (1:00 – 5:00 | 240 segundos)

| Tiempo | Módulo / Acción en pantalla | Locución |
|---|---|---|
| **1:00 – 1:25** | **Acceso y Seguridad (`/login`)** — Iniciar sesión con cuenta demo (sin mostrar contraseña) → entrar a **Inicio** | *"Ingresamos a la aplicación desplegada en Vercel, conectada a nuestra API FastAPI y PostgreSQL en Render. La autenticación utiliza JWT almacenado exclusivamente en memoria para mitigar riesgos XSS del OWASP Top 10."* |
| **1:25 – 2:05** | **Inicio / Panel de Indicadores** — Recorrer tarjetas KPI, distribución de pedidos/distritos y estimación de emisiones CO₂ | *"En el panel de inicio observamos en tiempo real el resumen operativo: pedidos por estado, capacidad disponible de la flota, conductores activos, clientes por distrito y la estimación de emisiones de CO₂ basada en factores IPCC/DEFRA y MINAM, integrando criterios de sostenibilidad directamente en la toma de decisiones."* |
| **2:05 – 2:55** | **Vehículos** — Mostrar listado paginado (12 por página), filtrar, crear un vehículo de prueba (ej. `ECO-2026`, capacidad `1500 kg`), editar su estado y confirmar persistencia | *"Pasamos al módulo de **Vehículos**. Todas las tablas utilizan paginación real en SQL con límite de 12 registros y caché ETag privado, evitando descargar colecciones completas. Registramos un nuevo vehículo con su capacidad de carga —clave para salud y seguridad vial evitando sobrepeso—, lo editamos y verificamos la persistencia inmediata en PostgreSQL."* |
| **2:55 – 3:30** | **Conductores y Clientes** — Navegar a **Conductores** (mostrar licencias/disponibilidad) y luego a **Clientes** (mostrar correo único y filtros) | *"En **Conductores** gestionamos licencias vigentes y disponibilidad operativa. En **Clientes** controlamos direcciones de Lima Este y garantizamos integridad de datos mediante migraciones Alembic con restricción única de correo electrónico."* |
| **3:30 – 4:25** | **Pedidos** — Crear un nuevo pedido seleccionando cliente desde el selector paginado, asignar peso/estado, guardar y verificar actualización | *"Ahora creamos un **Pedido** nuevo. El selector de clientes mantiene paginación sin perder la selección al cambiar de página. Guardamos el pedido, comprobamos su registro inmediato en la tabla y validamos la integración end-to-end entre React y FastAPI."* |
| **4:25 – 4:50** | **CI/CD y Calidad (`GitHub Actions`)** — Cambiar a la pestaña de Actions mostrando `CI`, `Tests` (pytest + Vitest + Playwright 3 navegadores), `CodeQL`, `Green IT` y `Deploy production` en verde | *"Detrás de esta aplicación opera un pipeline automatizado en GitHub Actions: cada cambio pasa por análisis estático, pruebas en SQLite y PostgreSQL, pruebas E2E con Playwright en Chromium, Firefox y WebKit, escaneo CodeQL y auditoría Green IT antes de promoverse a producción en Render y Vercel."* |
| **4:50 – 5:00** | Volver a EcoLogística Lima (pantalla de Inicio) | *"EcoLogística Lima entrega hoy una base operativa segura, accesible y ecoeficiente, lista para escalar hacia la optimización de rutas en su segunda fase. Muchas gracias."* |

---

## Verificación post-producción (obligatoria)

```bash
ffprobe -v error -show_entries format=duration -of csv=p=0 "docs/05 Video proyecto/EcoLogistica Lima - Pitch y Demo V_1_0_0.mp4"
# Debe estar entre 285 y 315 segundos (5 min ± 15 s)
```

---

## Historial de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 1.0.0 | 30/11/2026 | Equipo EcoLogística Lima | Creación del guion cronometrado de 5 minutos (Pitch + Demo) para la entrega final. |
