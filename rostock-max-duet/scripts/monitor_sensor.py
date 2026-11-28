#!/usr/bin/env python3
"""Monitor del sensor HE280 por WiFi (solo lectura, stdlib).

Lee /rr_status ~4 veces por segundo mientras la impresora imprime y:
  - guarda todo en monitor/sensor_<fecha>.csv
  - resume por capa (% del tiempo con el sensor disparado)
  - AVISA (notificación de macOS + sonido) si:
      * CHOQUE: en capa >= 3, el sensor queda disparado mucho más que lo normal
        de esa impresión durante una ventana de 6 s (esquina levantada, gota, golpe).
      * ATASCO: en capa 1, imprimiendo, el sensor no dispara en 20 s
        (no está saliendo plástico o la boquilla está alta).
  - Con --pausar, además manda M25 (pausa) en un CHOQUE. Por defecto NO pausa.

Uso:  python3 -I monitor_sensor.py [--ip <IP-de-la-Duet>] [--pausar]
"""
import argparse, csv, json, math, os, subprocess, sys, time, urllib.request
from collections import deque, defaultdict

p = argparse.ArgumentParser()
p.add_argument("--ip", required=True)
p.add_argument("--pausar", action="store_true", help="pausar (M25) al detectar choque")
p.add_argument("--umbral", type=int, default=100, help="valor a partir del cual cuenta como disparado")
a = p.parse_args()
H = f"http://{a.ip}"

here = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(here, "monitor"), exist_ok=True)
stamp = time.strftime("%Y%m%d-%H%M%S")
csv_path = os.path.join(here, "monitor", f"sensor_{stamp}.csv")
log_path = os.path.join(here, "monitor", f"alertas_{stamp}.log")

def get(path):
    return urllib.request.urlopen(H + path, timeout=4).read()

def log(msg):
    line = time.strftime("%H:%M:%S ") + msg
    print(line, flush=True)
    with open(log_path, "a") as f:
        f.write(line + "\n")

def alerta(titulo, msg):
    log(f"ALERTA {titulo}: {msg}")
    try:
        subprocess.run(["osascript", "-e",
                        f'display notification "{msg}" with title "Rostock: {titulo}" sound name "Sosumi"'],
                       timeout=5)
    except Exception:
        pass

win = deque()               # (t, disparado) últimos 6 s
WIN = 6.0
por_capa = defaultdict(lambda: [0, 0])  # capa -> [disparadas, total]
ultimo_disparo = time.time()
ultima_alerta = 0.0
capa_prev = None
errores = 0

log(f"Monitor iniciado. IP {a.ip}. Pausar en choque: {'SÍ' if a.pausar else 'no (solo aviso)'}")
log(f"CSV: {csv_path}")

with open(csv_path, "w", newline="") as fcsv:
    w = csv.writer(fcsv)
    w.writerow(["t", "status", "capa", "probe", "x", "y", "z", "t_boquilla", "t_cama", "fan0"])
    while True:
        try:
            d = json.loads(get("/rr_status?type=3"))
            errores = 0
        except Exception as e:
            errores += 1
            if errores in (5, 60):
                alerta("Sin conexión", f"No responde la impresora ({e.__class__.__name__})")
            time.sleep(1)
            continue

        t = time.time()
        st = d.get("status")
        capa = d.get("currentLayer") or 0
        pv = d.get("sensors", {}).get("probeValue", 0)
        x, y, z = (d.get("coords", {}).get("xyz") or [0, 0, 0])[:3]
        temps = d.get("temps", {}).get("current", [0, 0])
        fan0 = (d.get("params", {}).get("fanPercent") or [0])[0]
        w.writerow([f"{t:.2f}", st, capa, pv, x, y, z, temps[1] if len(temps) > 1 else "", temps[0], fan0])
        fcsv.flush()

        if st in ("I", "C", "S"):  # en reposo / config / detenida
            if st == "I" and capa_prev is not None:
                log("Impresión terminada o cancelada. Fin del monitor.")
                break
            time.sleep(1)
            continue
        if st != "P":
            time.sleep(0.5)
            continue

        disp = pv >= a.umbral
        por_capa[capa][0] += disp
        por_capa[capa][1] += 1
        if disp:
            ultimo_disparo = t

        if capa != capa_prev:
            if capa_prev is not None and por_capa[capa_prev][1]:
                dd, tt = por_capa[capa_prev]
                log(f"Capa {capa_prev}: sensor disparado {100*dd/tt:.0f}% ({tt} lecturas)")
            capa_prev = capa
            win.clear()

        win.append((t, disp))
        while win and t - win[0][0] > WIN:
            win.popleft()
        frac = sum(v for _, v in win) / len(win)

        # base: % disparado en las capas >=3 ya terminadas
        base_d = sum(v[0] for k, v in por_capa.items() if 3 <= k < capa)
        base_t = sum(v[1] for k, v in por_capa.items() if 3 <= k < capa)
        base = base_d / base_t if base_t > 200 else None

        if capa >= 3 and base is not None and len(win) >= 15 and t - ultima_alerta > 60:
            limite = max(0.6, base * 2.5)
            if frac >= limite:
                ultima_alerta = t
                alerta("Posible CHOQUE",
                       f"Capa {capa}: sensor {100*frac:.0f}% en 6 s (normal {100*base:.0f}%) en X{x:.0f} Y{y:.0f}")
                if a.pausar:
                    try:
                        get("/rr_gcode?gcode=M25")
                        log("Pausa enviada (M25).")
                    except Exception as e:
                        log(f"No se pudo pausar: {e}")

        if capa == 1 and t - ultimo_disparo > 20 and t - ultima_alerta > 60:
            ultima_alerta = t
            alerta("Posible ATASCO", f"Capa 1: el sensor no dispara hace 20 s en X{x:.0f} Y{y:.0f}")

        time.sleep(0.25)
