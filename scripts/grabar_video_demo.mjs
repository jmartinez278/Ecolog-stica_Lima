/**
 * Graba la pista de pantalla (1920x1080) siguiendo los tiempos de
 * docs/05 Video proyecto/Guion del video V_1_0_0.md (~5 min) para agregar narración de fondo.
 *
 * Uso (desde la raíz o desde src/frontend, donde está instalado playwright):
 *   set DEMO_EMAIL=admin@ecologistica.pe
 *   set DEMO_PASSWORD=TU_PASSWORD
 *   node scripts/grabar_video_demo.mjs
 *
 * Salida: docs/05 Video proyecto/captura-pantalla-demo.webm
 * (Importar en Clipchamp junto a la pista de audio del narrador y exportar MP4 HD 1080p o 720p < 95 MB.)
 */
import { createRequire } from 'node:module';
import { mkdirSync, renameSync } from 'node:fs';
import path from 'node:path';
import process from 'node:process';

const require = createRequire(new URL('../src/frontend/package.json', import.meta.url));
const { chromium } = require('@playwright/test');

const BASE_URL = process.env.DEMO_BASE_URL || 'https://ecologistica-lima.vercel.app';
const ACTIONS_URL = 'https://github.com/jmartinez278/Ecolog-stica_Lima/actions';
const EMAIL = process.env.DEMO_EMAIL;
const PASSWORD = process.env.DEMO_PASSWORD;
const OUT_DIR = path.resolve('docs/05 Video proyecto');
const TARGET_VIDEO = path.join(OUT_DIR, 'captura-pantalla-demo.webm');

if (!EMAIL || !PASSWORD) {
  console.error('Faltan variables de entorno DEMO_EMAIL y DEMO_PASSWORD.');
  process.exit(1);
}

const wait = (ms) => new Promise((r) => setTimeout(r, ms));

async function smoothScroll(page, y, step = 120, delay = 90) {
  const current = await page.evaluate(() => window.scrollY);
  const dir = y > current ? 1 : -1;
  for (let pos = current; dir > 0 ? pos < y : pos > y; pos += dir * step) {
    await page.evaluate((p) => window.scrollTo(0, p), pos);
    await wait(delay);
  }
  await page.evaluate((p) => window.scrollTo(0, p), y);
}

async function run() {
  mkdirSync(OUT_DIR, { recursive: true });

  // Precalentar API antes de iniciar la grabación
  console.log('Precalentando API de producción...');
  try {
    await fetch('https://ecologistica-lima-api-ktea.onrender.com/health');
  } catch {
    // Continuar incluso si el primer ping tarda
  }

  const browser = await chromium.launch({ headless: false });
  const context = await browser.newContext({
    viewport: { width: 1920, height: 1080 },
    recordVideo: { dir: OUT_DIR, size: { width: 1920, height: 1080 } },
  });
  const page = await context.newPage();

  try {
    // 0:00 - 1:00 | Segmento 1: Elevator Pitch sobre pantalla de acceso
    console.log('[0:00-1:00] Pantalla de acceso (Elevator Pitch)...');
    await page.goto(BASE_URL, { waitUntil: 'networkidle' });
    await wait(55_000);

    // 1:00 - 1:25 | Login (sin mostrar contraseña: input type=password)
    console.log('[1:00-1:25] Inicio de sesión seguro...');
    await page.getByLabel(/correo/i).fill(EMAIL);
    await page.getByLabel(/contrase/i).fill(PASSWORD);
    await wait(1_500);
    await page.getByRole('button', { name: /ingresar|iniciar/i }).click();
    await page.waitForSelector('h1', { timeout: 30_000 });
    await wait(15_000);

    // 1:25 - 2:05 | Inicio + Panel de Indicadores y Emisiones CO2e
    console.log('[1:25-2:05] Panel de Inicio e Indicadores CO2e...');
    await smoothScroll(page, 420);
    await wait(22_000);
    await smoothScroll(page, 0);
    await wait(12_000);

    // 2:05 - 2:55 | Vehículos
    console.log('[2:05-2:55] Módulo de Vehículos...');
    await page.getByRole('button', { name: /vehículos/i }).first().click();
    await wait(6_000);
    await smoothScroll(page, 300);
    await wait(22_000);
    await smoothScroll(page, 0);
    await wait(16_000);

    // 2:55 - 3:30 | Conductores y Clientes
    console.log('[2:55-3:30] Conductores y Clientes...');
    await page.getByRole('button', { name: /conductores/i }).first().click();
    await wait(16_000);
    await page.getByRole('button', { name: /clientes/i }).first().click();
    await wait(17_000);

    // 3:30 - 4:25 | Pedidos
    console.log('[3:30-4:25] Módulo de Pedidos...');
    await page.getByRole('button', { name: /pedidos/i }).first().click();
    await wait(10_000);
    await smoothScroll(page, 340);
    await wait(24_000);
    await smoothScroll(page, 0);
    await wait(16_000);

    // 4:25 - 4:50 | GitHub Actions (CI/CD, Tests, CodeQL, Green IT, Deploy)
    console.log('[4:25-4:50] GitHub Actions CI/CD...');
    await page.goto(ACTIONS_URL, { waitUntil: 'domcontentloaded' });
    await wait(24_000);

    // 4:50 - 5:00 | Regreso a EcoLogística Lima para cierre
    console.log('[4:50-5:00] Cierre en EcoLogística Lima...');
    await page.goto(BASE_URL, { waitUntil: 'networkidle' });
    await wait(10_000);
  } finally {
    const video = page.video();
    await context.close();
    await browser.close();
    if (video) {
      const rawPath = await video.path();
      renameSync(rawPath, TARGET_VIDEO);
      console.log(`Grabación guardada en: ${TARGET_VIDEO}`);
      console.log('Siguiente paso: abrir en Clipchamp, añadir narración siguiendo el guion y exportar MP4 < 95 MB.');
    }
  }
}

run().catch((err) => {
  console.error(err);
  process.exit(1);
});
