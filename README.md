# Laboratorio de impresión 3D · 3D printing lab

[Español](#español) · [English](#english)

## Español
Trabajo práctico con impresoras 3D de tres cinemáticas distintas y tres firmwares:
calibración, diagnóstico de fallas, configuración de firmware y adaptación de diseño.

| Máquina | Cinemática | Firmware | Qué hice |
|---|---|---|---|
| [Rostock MAX v3.2](rostock-max-duet/) | Delta | RepRapFirmware (Duet WiFi) | Reparación y recalibración completa. Ver abajo |
| [OLSK 800³](olsk-800-klipper/) | CoreXY, gran formato | Klipper | Adaptación del diseño open source de 1 m³ a 800³ |
| Creality Ender 3 V2 | Cartesiana | Marlin | Producción de piezas funcionales: soportes, ductos, jigs y refacciones automotrices |

### Rostock MAX (delta) — reparación y calibración
Máquina que llegó sin funcionar bien. Problemas encontrados y resueltos:
- **Homing** que ignoraba los finales de carrera (`G28` con `H2` → `H1` y segundo toque lento).
- **Extrusor** al doble de pasos (`M92 E182` → `E92`).
- **Calibración delta manual en 13 puntos** con hoja de papel: desviación de 0.376 a 0.072 mm.
  Se descartó la autocalibración (`G32`) porque el sensor HE280 mide ~0.4 mm mal en las orillas.
- **Heat creep / atasco**: el ventilador del disipador estaba desactivado por una línea de `config.g`.
- **Fuente de poder** reparada (estable 11.7–12.0 V con cama y hotend al máximo).
- Mapa de alturas manual y **scripts en Python** que generan G-code de prueba de primera capa y
  monitorean el sensor durante la impresión.

Todo está en la [bitácora](rostock-max-duet/BITACORA.md), con la configuración de la SD y los scripts.

### OLSK 800³ (CoreXY, Klipper)
Escalado del diseño abierto [OLSK Large 3D Printer](https://github.com/Open-Lab-Starter-Kit/OLSK-Large-3D-Printer)
a 800×800×800 mm: se escalan longitudes lineales (perfiles, guías, bandas), no la geometría de las piezas, y se
recalculan límites, homing y nivelación del gantry en `printer.cfg`. Licencia GPL-3.0 (ver `olsk-800-klipper/NOTICE.md`).

---

## English
Hands-on work with three printer kinematics (delta, CoreXY, cartesian) and three firmwares (RepRapFirmware, Klipper, Marlin):
- **Rostock MAX v3.2 (Duet/RRF)**: full repair and recalibration — homing fix, extruder steps, manual 13-point delta
  calibration (deviation 0.376 → 0.072 mm), heat-creep root cause, PSU repair, Python G-code and monitoring scripts.
- **OLSK 800³ (Klipper)**: scaled the open-source OLSK Large 3D Printer from 1 m³ to 800³ and adapted its Klipper config.
- **Ender 3 V2 (Marlin)**: production of functional parts (mounts, ducts, jigs, automotive spares).

**Autor / Author:** Marco Rodríguez · Ensenada, B.C., México
