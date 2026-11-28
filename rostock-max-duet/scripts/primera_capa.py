#!/usr/bin/env python3
"""Genera G-code de prueba de primera capa para Rostock MAX v3.2 (Duet, RRF 2.02).
Uso: python3 primera_capa.py [salida.gcode]
"""
import math, sys

NOZZLE_T = 235      # HIPS
BED_T    = 80
LAYER    = 0.30     # mm
WIDTH    = 0.60     # boquilla 0.5 mm
FIL_D    = 1.75
SPEED    = 10       # mm/s primera capa (lenta para adherencia)
TRAVEL   = 120      # mm/s
SQ       = 25       # lado de cada cuadro
CENTERS  = [(0, 0), (0, 80), (69.3, -40), (-69.3, -40), (0, -80)]

E_PER_MM = (LAYER * WIDTH) / (math.pi * (FIL_D / 2) ** 2)
out = []
pos = [0.0, 0.0]

def g(s): out.append(s)
def travel(x, y):
    g(f"G1 Z{LAYER+1:.2f} F3000"); g(f"G1 X{x:.2f} Y{y:.2f} F{TRAVEL*60}")
    g(f"G1 Z{LAYER:.2f} F1200"); g("G1 E1.0 F1800"); pos[:] = [x, y]
def ext(x, y):
    d = math.hypot(x - pos[0], y - pos[1])
    g(f"G1 X{x:.2f} Y{y:.2f} E{d*E_PER_MM:.4f} F{SPEED*60}"); pos[:] = [x, y]

g("; Prueba de primera capa - Rostock MAX v3.2 / HIPS")
g(f"M140 S{BED_T}"); g(f"G10 P0 S{NOZZLE_T} R{NOZZLE_T}"); g("T0")
g("; G28 se hace antes, manual y verificado"); g(f"M190 S{BED_T}"); g(f"M109 S{NOZZLE_T}")
g("G90"); g("M83"); g("M106 S0")
g("G1 X0 Y0 Z20 F3000"); g("G1 E15 F150"); g("G1 E-0.5 F1800")  # cebar boquilla

# circulo de purga r=110, 2 vueltas
r = 110
travel(r, 0)
for k in range(1, 2 * 120 + 1):
    a = 2 * math.pi * k / 120
    rr = r - (0 if k <= 120 else WIDTH)
    ext(rr * math.cos(a), rr * math.sin(a))
g("G1 E-1.0 F1800")

# cuadros rellenos (zigzag)
for cx, cy in CENTERS:
    x0, y0 = cx - SQ / 2, cy - SQ / 2
    travel(x0, y0)
    for p in (( x0+SQ, y0), (x0+SQ, y0+SQ), (x0, y0+SQ), (x0, y0)):
        ext(*p)
    n = int(SQ / WIDTH)
    for i in range(1, n):
        y = y0 + i * WIDTH
        xs = (x0 + WIDTH, x0 + SQ - WIDTH) if i % 2 else (x0 + SQ - WIDTH, x0 + WIDTH)
        ext(xs[0], y); ext(xs[1], y)
    g("G1 E-1.0 F1800")

g("G1 Z30 F3000"); g("M104 S0"); g("; cama se queda en 80 y motores sin soltar (conserva homing)")
open(sys.argv[1] if len(sys.argv) > 1 else "primera_capa.gcode", "w").write("\n".join(out) + "\n")
print(f"OK {len(out)} lineas, E/mm={E_PER_MM:.4f}")
