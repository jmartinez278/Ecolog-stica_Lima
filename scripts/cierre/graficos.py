"""Genera gráficos PNG reproducibles de cierre (EVM, Burbujas SPI/CPI/CSI, Gauges y Mood Chart)
a partir de docs/04 Cierre/datos/evm.csv usando Pillow (sin dependencias externas pesadas).

Uso:
    python scripts/cierre/graficos.py
"""
from __future__ import annotations

import csv
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
CIERRE_DIR = ROOT / "docs" / "04 Cierre"
CSV_PATH = CIERRE_DIR / "datos" / "evm.csv"

BAC = 158928.0
PURPLE = (104, 2, 193)
BLUE = (2, 86, 198)
TEAL = (14, 124, 102)
AMBER = (217, 119, 6)
RED = (220, 38, 38)
SLATE = (30, 41, 59)
MUTED = (100, 116, 139)
GRID = (226, 232, 240)
BG = (248, 250, 252)
WHITE = (255, 255, 255)


def get_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (
        ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"]
        if bold
        else ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"]
    )
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def load_evm() -> list[dict[str, float | str]]:
    rows: list[dict[str, float | str]] = []
    with CSV_PATH.open("r", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            rows.append({
                "corte": r["corte"],
                "fecha": r["fecha"],
                "pv_acum": float(r["pv_acum"]),
                "ev_acum": float(r["ev_acum"]),
                "ac_acum": float(r["ac_acum"]),
                "sv": float(r["sv"]),
                "cv": float(r["cv"]),
                "spi": float(r["spi"]),
                "cpi": float(r["cpi"]),
                "csi": float(r["csi"]),
            })
    return rows


def draw_dashed_line(draw: ImageDraw.ImageDraw, p1: tuple[float, float], p2: tuple[float, float],
                     fill: tuple[int, int, int], width: int = 3, dash: int = 12, gap: int = 8) -> None:
    x1, y1 = p1
    x2, y2 = p2
    dist = math.hypot(x2 - x1, y2 - y1)
    if dist == 0:
        return
    dx = (x2 - x1) / dist
    dy = (y2 - y1) / dist
    pos = 0.0
    while pos < dist:
        end = min(pos + dash, dist)
        draw.line([(x1 + dx * pos, y1 + dy * pos), (x1 + dx * end, y1 + dy * end)], fill=fill, width=width)
        pos += dash + gap


def plot_evm_trend(rows: list[dict[str, float | str]]) -> None:
    W, H = 1900, 1080
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)

    f_title = get_font(38, True)
    f_sub = get_font(24, False)
    f_axis = get_font(24, False)
    f_val = get_font(22, True)
    f_leg = get_font(24, True)

    d.text((90, 42), "Curva S de Valor Ganado (PV, EV y AC acumulado)", fill=SLATE, font=f_title)
    d.text((90, 92), "Escenario simulado declarado · BAC = S/ 158 928 (incluye contingencia S/ 17 028)", fill=MUTED, font=f_sub)

    left, top, right, bottom = 170, 170, 1810, 900
    d.rectangle([left, top, right, bottom], fill=BG, outline=GRID, width=2)

    y_max = 175000.0
    for yv in range(0, 175001, 25000):
        y = bottom - (yv / y_max) * (bottom - top)
        d.line([(left, y), (right, y)], fill=GRID, width=2)
        d.text((55, y - 14), f"S/ {yv // 1000:>3}k", fill=MUTED, font=f_axis)

    # BAC line
    y_bac = bottom - (BAC / y_max) * (bottom - top)
    draw_dashed_line(d, (left, y_bac), (right, y_bac), PURPLE, width=3, dash=14, gap=10)
    d.text((right - 290, y_bac - 34), "BAC: S/ 158 928", fill=PURPLE, font=f_val)

    n = len(rows)
    xs = [left + 110 + i * ((right - left - 220) / max(1, n - 1)) for i in range(n)]

    def y_of(v: float) -> float:
        return bottom - (v / y_max) * (bottom - top)

    pv_pts = [(xs[i], y_of(float(rows[i]["pv_acum"]))) for i in range(n)]
    ev_pts = [(xs[i], y_of(float(rows[i]["ev_acum"]))) for i in range(n)]
    ac_pts = [(xs[i], y_of(float(rows[i]["ac_acum"]))) for i in range(n)]

    for i in range(n - 1):
        d.line([pv_pts[i], pv_pts[i + 1]], fill=BLUE, width=6)
        d.line([ev_pts[i], ev_pts[i + 1]], fill=TEAL, width=6)
        draw_dashed_line(d, ac_pts[i], ac_pts[i + 1], RED, width=5, dash=16, gap=10)

    for i, r in enumerate(rows):
        x = xs[i]
        d.text((x - 52, bottom + 22), str(r["corte"]), fill=SLATE, font=f_axis)
        d.text((x - 58, bottom + 54), str(r["fecha"]), fill=MUTED, font=get_font(19))

        for pt, col in [(pv_pts[i], BLUE), (ev_pts[i], TEAL), (ac_pts[i], RED)]:
            d.ellipse([pt[0] - 10, pt[1] - 10, pt[0] + 10, pt[1] + 10], fill=col, outline=WHITE, width=3)

        pv_k = float(r["pv_acum"]) / 1000.0
        ac_k = float(r["ac_acum"]) / 1000.0
        ev_k = float(r["ev_acum"]) / 1000.0
        d.text((ac_pts[i][0] - 32, ac_pts[i][1] - 36), f"{ac_k:.1f}k", fill=RED, font=f_val)
        if i == n - 1:
            d.text((pv_pts[i][0] - 95, pv_pts[i][1] - 34), f"PV {pv_k:.1f}k", fill=BLUE, font=f_val)
            d.text((ev_pts[i][0] - 95, ev_pts[i][1] + 16), f"EV {ev_k:.1f}k", fill=TEAL, font=f_val)
        else:
            d.text((pv_pts[i][0] - 32, pv_pts[i][1] + 16), f"{pv_k:.1f}k", fill=BLUE, font=f_val)

    # Legend
    lx, ly = left + 35, top + 24
    d.rectangle([lx - 15, ly - 10, lx + 470, ly + 135], fill=WHITE, outline=GRID, width=2)
    for idx, (col, label) in enumerate([
        (BLUE, "PV — Valor Planificado acumulado"),
        (TEAL, "EV — Valor Ganado acumulado"),
        (RED, "AC — Costo Real acumulado (simulado)"),
    ]):
        yy = ly + idx * 42
        d.line([(lx, yy + 14), (lx + 42, yy + 14)], fill=col, width=6)
        d.text((lx + 56, yy), label, fill=SLATE, font=f_leg)

    img.resize((950, 540), Image.Resampling.LANCZOS).save(CIERRE_DIR / "evm-tendencia.png")


def plot_bubbles(rows: list[dict[str, float | str]]) -> None:
    W, H = 1720, 1080
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)

    f_title = get_font(38, True)
    f_sub = get_font(24, False)
    f_axis = get_font(24, False)
    f_val = get_font(22, True)

    d.text((90, 42), "Relación Costo–Cronograma (SPI vs. CPI, tamaño = CSI)", fill=SLATE, font=f_title)
    d.text((90, 92), "Evolución por corte Sprint 1 → Cierre (30/11/2026) · CSI = SPI × CPI", fill=MUTED, font=f_sub)

    left, top, right, bottom = 180, 170, 1620, 920
    d.rectangle([left, top, right, bottom], fill=BG, outline=GRID, width=2)

    x_min, x_max = 0.85, 1.05
    y_min, y_max = 0.88, 1.04

    def px(v: float) -> float:
        return left + ((v - x_min) / (x_max - x_min)) * (right - left)

    def py(v: float) -> float:
        return bottom - ((v - y_min) / (y_max - y_min)) * (bottom - top)

    # Optimal and attention zones
    x1, y1 = px(1.0), py(1.0)
    d.rectangle([x1, top, right, y1], fill=(220, 252, 231))
    d.rectangle([left, y1, x1, bottom], fill=(254, 226, 226))
    d.rectangle([left, top, right, bottom], outline=GRID, width=2)

    for xv in [0.85, 0.90, 0.95, 1.00, 1.05]:
        xx = px(xv)
        d.line([(xx, top), (xx, bottom)], fill=GRID, width=2)
        d.text((xx - 24, bottom + 18), f"{xv:.2f}", fill=MUTED, font=f_axis)
    for yv in [0.88, 0.92, 0.96, 1.00, 1.04]:
        yy = py(yv)
        d.line([(left, yy), (right, yy)], fill=GRID, width=2)
        d.text((95, yy - 14), f"{yv:.2f}", fill=MUTED, font=f_axis)

    draw_dashed_line(d, (x1, top), (x1, bottom), SLATE, width=3)
    draw_dashed_line(d, (left, y1), (right, y1), SLATE, width=3)

    d.text((x1 + 18, top + 18), "Zona Óptima (SPI ≥ 1, CPI ≥ 1)", fill=TEAL, font=f_val)
    d.text((left + 20, bottom - 46), "Zona de Atención (SPI < 1, CPI < 1)", fill=RED, font=f_val)

    palette = [(37, 99, 235), (2, 132, 199), (14, 124, 102), (217, 119, 6), (220, 38, 38)]
    label_offsets = [(46, -24), (46, -6), (46, -24), (-220, -16), (48, -26)]

    for i, r in enumerate(rows):
        cx, cy = px(float(r["spi"])), py(float(r["cpi"]))
        csi = float(r["csi"])
        rad = 22 + (csi ** 2) * 28
        col = palette[i % len(palette)]
        d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=col, outline=WHITE, width=4)
        ox, oy = label_offsets[i]
        d.text((cx + ox, cy + oy), f"{r['corte']} (CSI {csi:.2f})", fill=SLATE, font=f_val)

    d.text((680, bottom + 68), "SPI — Índice de Desempeño del Cronograma (EV / PV)", fill=SLATE, font=get_font(25, True))
    d.text((22, 175), "CPI", fill=SLATE, font=get_font(25, True))

    img.resize((860, 540), Image.Resampling.LANCZOS).save(CIERRE_DIR / "burbujas-spi-cpi-csi.png")


def draw_gauge(d: ImageDraw.ImageDraw, cx: int, cy: int, r: int, value: float, title: str, badge: str) -> None:
    bbox = [cx - r, cy - r, cx + r, cy + r]
    # Pillow angles: 0 = 3 o'clock, 180 = 9 o'clock, clockwise
    # Map 0.6 -> 180 deg, 1.2 -> 360 deg
    def v2a(v: float) -> float:
        clamped = max(0.6, min(1.2, v))
        return 180.0 + ((clamped - 0.6) / 0.6) * 180.0

    d.pieslice(bbox, v2a(0.6), v2a(0.85), fill=(252, 165, 165), outline=WHITE, width=4)
    d.pieslice(bbox, v2a(0.85), v2a(0.95), fill=(252, 211, 77), outline=WHITE, width=4)
    d.pieslice(bbox, v2a(0.95), v2a(1.2), fill=(134, 239, 172), outline=WHITE, width=4)
    inner = int(r * 0.68)
    d.ellipse([cx - inner, cy - inner, cx + inner, cy + inner], fill=WHITE)
    d.rectangle([cx - r - 4, cy + 2, cx + r + 4, cy + r + 4], fill=WHITE)

    ang = math.radians(v2a(value))
    nx = cx + int(r * 0.78 * math.cos(ang))
    ny = cy + int(r * 0.78 * math.sin(ang))
    d.line([(cx, cy), (nx, ny)], fill=SLATE, width=9)
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=SLATE)

    f_num = get_font(42, True)
    f_ttl = get_font(28, True)
    f_bdg = get_font(22, False)
    d.text((cx - 72, cy + 22), f"{value:.4f}", fill=SLATE, font=f_num)
    d.text((cx - 105, cy + 74), title, fill=PURPLE, font=f_ttl)
    d.text((cx - 95, cy + 112), badge, fill=MUTED, font=f_bdg)


def plot_gauges_and_bars(rows: list[dict[str, float | str]]) -> None:
    last = rows[-1]
    spi = float(last["spi"])
    cpi = float(last["cpi"])
    csi = float(last["csi"])

    W, H = 2000, 1140
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)

    d.text((90, 38), "Medidores de Desempeño EVM y Avance sobre BAC (30/11/2026)", fill=SLATE, font=get_font(38, True))
    d.text((90, 88), "Umbrales RAG: Verde ≥ 0,95 · Ámbar 0,85–0,94 · Rojo < 0,85", fill=MUTED, font=get_font(24))

    draw_gauge(d, 380, 400, 210, spi, "SPI Acumulado", "Ámbar (0,9000)")
    draw_gauge(d, 1000, 400, 210, cpi, "CPI Acumulado", "Ámbar (0,9116)")
    draw_gauge(d, 1620, 400, 210, csi, "CSI (SPI × CPI)", "Atención (0,8204)")

    # Horizontal bar chart
    left, top, right, bottom = 460, 620, 1840, 1020
    d.rectangle([left, top, right, bottom], fill=BG, outline=GRID, width=2)
    d.text((90, 575), "Avance acumulado como porcentaje del BAC (S/ 158 928)", fill=SLATE, font=get_font(28, True))

    items = [
        ("Planificado (PV / BAC)", float(last["pv_acum"]) / BAC * 100.0, BLUE),
        ("Ganado (EV / BAC)", float(last["ev_acum"]) / BAC * 100.0, TEAL),
        ("Gastado (AC / BAC)", float(last["ac_acum"]) / BAC * 100.0, AMBER),
    ]
    f_lbl = get_font(26, True)
    for idx, (label, pct, col) in enumerate(items):
        y0 = top + 48 + idx * 118
        y1 = y0 + 68
        d.text((95, y0 + 18), label, fill=SLATE, font=f_lbl)
        bw = (pct / 100.0) * (right - left - 140)
        d.rounded_rectangle([left, y0, left + bw, y1], radius=10, fill=col)
        d.text((left + bw + 20, y0 + 18), f"{pct:.2f} %", fill=SLATE, font=f_lbl)

    img.resize((1000, 570), Image.Resampling.LANCZOS).save(CIERRE_DIR / "gauges-spi-cpi.png")


def plot_mood_chart() -> None:
    sprints = ["Sprint 1", "Sprint 2", "Sprint 3", "Sprint Final"]
    members = [
        ("Marco J. Martinez", [4, 3, 4, 4], (37, 99, 235)),
        ("Jhon R. Paitan", [4, 3, 4, 3], (14, 124, 102)),
        ("Luis A. Gonzalo", [3, 3, 4, 4], (217, 119, 6)),
        ("Rodrigo V. Arce", [4, 2, 3, 4], (220, 38, 38)),
        ("Piero P. Chaupis", [3, 3, 4, 4], (100, 116, 139)),
    ]
    avg = [3.6, 2.8, 3.8, 3.8]

    W, H = 1800, 1000
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)

    d.text((90, 38), "Mood Chart del Equipo (5 Integrantes)", fill=SLATE, font=get_font(38, True))
    d.text((90, 88), "Escala 1 (muy negativo) a 5 (muy positivo) · Escenario simulado declarado", fill=MUTED, font=get_font(24))

    left, top, right, bottom = 150, 160, 1340, 860
    d.rectangle([left, top, right, bottom], fill=BG, outline=GRID, width=2)

    def y_of(v: float) -> float:
        return bottom - ((v - 1.0) / 4.2) * (bottom - top)

    for v in [1, 2, 3, 4, 5]:
        yy = y_of(float(v))
        d.line([(left, yy), (right, yy)], fill=GRID, width=2)
        d.text((95, yy - 14), str(v), fill=MUTED, font=get_font(24))

    xs = [left + 120 + i * ((right - left - 240) / 3.0) for i in range(4)]
    for i, sp in enumerate(sprints):
        d.text((xs[i] - 52, bottom + 24), sp, fill=SLATE, font=get_font(25, True))

    for _, vals, col in members:
        pts = [(xs[i], y_of(float(vals[i]))) for i in range(4)]
        for i in range(3):
            d.line([pts[i], pts[i + 1]], fill=col, width=4)
        for p in pts:
            d.ellipse([p[0] - 8, p[1] - 8, p[0] + 8, p[1] + 8], fill=col, outline=WHITE, width=2)

    avg_pts = [(xs[i], y_of(avg[i])) for i in range(4)]
    for i in range(3):
        d.line([avg_pts[i], avg_pts[i + 1]], fill=PURPLE, width=8)
    for i, p in enumerate(avg_pts):
        d.ellipse([p[0] - 13, p[1] - 13, p[0] + 13, p[1] + 13], fill=PURPLE, outline=WHITE, width=3)
        d.text((p[0] - 20, p[1] - 44), f"{avg[i]:.1f}", fill=PURPLE, font=get_font(26, True))

    # Legend panel
    lx, ly = 1385, 220
    d.rectangle([lx - 20, ly - 20, 1755, ly + 390], fill=WHITE, outline=GRID, width=2)
    d.text((lx, ly), "Integrantes", fill=SLATE, font=get_font(26, True))
    for idx, (name, _, col) in enumerate(members):
        yy = ly + 50 + idx * 50
        d.line([(lx, yy + 14), (lx + 36, yy + 14)], fill=col, width=5)
        d.text((lx + 48, yy), name, fill=SLATE, font=get_font(22))
    yy = ly + 50 + len(members) * 50 + 16
    d.line([(lx, yy + 14), (lx + 36, yy + 14)], fill=PURPLE, width=8)
    d.text((lx + 48, yy), "Promedio equipo", fill=PURPLE, font=get_font(23, True))

    img.resize((900, 500), Image.Resampling.LANCZOS).save(CIERRE_DIR / "mood-chart.png")


def main() -> None:
    rows = load_evm()
    plot_evm_trend(rows)
    plot_bubbles(rows)
    plot_gauges_and_bars(rows)
    plot_mood_chart()
    print("Gráficos PNG generados correctamente en docs/04 Cierre/")


if __name__ == "__main__":
    main()
