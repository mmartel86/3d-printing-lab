# Rostock MAX v3.2 (Duet WiFi, RRF 2.02) — Progreso

Última sesión: 2026-11-21. IP: http://<IP-de-la-Duet> · USB: /dev/cu.usbmodemXXXX (cambia tras reinicios)

## Ya funciona y está guardado en la SD
- Switches y motores, vistos desde el lado de la fuente/fusibles:
  atrás = X · adelante izquierda = Y · adelante derecha = Z (motor y switch coinciden).
- `homedelta.g` corregido: antes usaba `H2` (ignoraba los switches). Ahora `H1`,
  sube 460 mm a F1000 y luego hace un segundo toque lento.
- Extrusor: `M92 E92.0` (antes 182, extruía el doble). Guardado en `config.g`.
- Calibración delta **manual con hoja, 13 puntos (S4), 2026-11-21**, boquilla limpia y cama a 80 °C:
  `M665 L291.500 R143.628 H396.386` (H +0.10 tras prueba, = babystep −0.10) · `M666 X-0.321 Y0.384 Z-0.063` (desviación 0.376 → 0.072).
  Verificado: centro roza a +0.05, punto (86.6,50) a −0.10 (desnivel local ~0.15 mm).
  Las calibraciones de ayer estaban falseadas por una bolita de HIPS en la punta.
- `cancel.g` y `stop.g`: al cancelar la **cama sigue en 80 °C**. La prueba ya no suelta motores al final.
- Mandar los `G30 P..` **por USB**, no por WiFi (por WiFi se perdieron y la calibración salió absurda).
- Fuente reparada: 11.7–12.0 V con cama y hotend al máximo, sin caídas.
- Respaldo de la SD: `rostock-max/sd-backup/`.

## Pendiente / notas para mañana
1. **Filamento roto atorado** en el tubo bowden/hotend. Calentar a 235 °C y sacarlo o empujarlo.
2. **Altura Z general**: en la impresión el punto bueno quedó entre babystep −0.35 y −0.45
   (−0.45 tapó la boquilla). **No está guardado**. Verificarlo con la boquilla limpia y,
   cuando esté confirmado, pasarlo a `M665 H` (subir H en esa cantidad) + `M500`.
3. **NO usar G32 / auto-calibración**: el sensor HE280 mide mal en las orillas (~0.4 mm)
   y `bed.g` borra la calibración manual.
4. **Homing dentro de un archivo de impresión falló varias veces** (X o Y). Hacer `G28`
   aparte y verificar antes de imprimir. `primera_capa.gcode` ya no trae G28.
5. Ventilador 1: ya arranca apagado (`M106 P1 S0` en `config.g`, 2026-11-21).
   (`M106 P1 S0`) para HIPS. Falta confirmar qué ventilador es físicamente.
6. HIPS: boquilla 235 °C, cama 80 °C, primera capa ~5 mm/s, sin ventilador.
   El vidrio sin adhesivo pega mal: conseguir laca o pegamento en barra.
7. Mantener la punta de la boquilla limpia: las bolitas de HIPS activan el sensor
   y falsean la prueba de la hoja.

## Archivos
- `rostock-max/primera_capa.py` → genera `primera_capa.gcode` (subido a /gcodes en la SD).

## Zonas a corregir (prueba primera capa 2026-11-21)
- Atrás, cuadro junto a torre X (~X 12, Y 90, cerca del punto 1): QUEDA ALTA. Líneas separadas (se ve vidrio entre ellas), puntas de las vueltas levantadas y una fila de bolitas. Corregir con mapa de alturas manual.
- Resto de cuadros: bien pegados y líneas unidas. En pasadas seguidas las puntas tienden a levantarse un poco (HIPS).
- Medición con hoja de la zona (cama 80, boquilla limpia, sin babystep): centro +0.05 · A(0,90) +0.05 · B(25,90) −0.05 · C(−25,90) +0.05 · D(0,65) 0.00 · P2(86.6,50) −0.10.
  => La zona de atrás está PAREJA (±0.05). El cuadro malo no fue por altura: sospecha de subextrusión momentánea (líneas separadas + fila de bolitas).
- Esquinas del cuadro (0,80): (−12.5,92.5) +0.05 · (12.5,92.5) −0.05 · (12.5,67.5) −0.025 · (−12.5,67.5) +0.05.
  => Lado derecho ~0.08 mm más bajo que el izquierdo. Diferencia pequeña.
- Reimpresión solo cuadro (0,80) con −0.10 mm: QUEDÓ BIEN. Altura −0.10 pasada a M665 H (396.286→396.386) y guardada con M500. Ya no hace falta babystep.
- Boquilla 0.8 quitada/reinstalada (2026-11-21 noche): punta quedó MÁS BAJA (roce subió de +0.15 a +0.25/0.40). H corregido a 396.260 (M500). (Regla: si la hoja roza a Z más alto, BAJAR H.). Referencia: en el centro la hoja debe rozar a Z +0.15.
- OJO: otra sesión (app Claude) sobrescribió config-override.g a las 20:12 con R142.5 H400. Restaurado. No mandar M665/M666/G32/M500 desde otras sesiones.
- Verificado tras H396.260: hoja roza justo a Z +0.15 en el centro. Calibración lista.
- Esquinas caja 150x100 (boquilla 0.8, H396.260; centro roza +0.15): (−60,85) +0.10 · (60,85) −0.10 · (60,−70) +0.15 · (−60,−70) +0.05. Atrás-derecha 0.25 mm más baja.
- heightmap.csv manual (3x3, X−60..60, Y−70..85) subido a /sys y respaldado. Se carga con G29 S1 DESPUÉS de G28. Valores = roce − 0.15 (negativo = cama más baja).
- caja_150_boquilla08_cal.gcode: G29 S1 tras G28, primera capa 235 °C, cama 80 °C. Est. 5h33m.

## Estado al cerrar (2026-11-22)
- Caja 150 en HIPS cancelada por warping en 2 esquinas (capa ~10). HIPS sin cerramiento se levanta.
- Cambio a PLA en curso. Al sacar el HIPS quedó un PEDAZO ATORADO dentro del hotend (heatbreak/bloque).
  La boquilla 0.8 está QUITADA. Siguiente: calentar a 235, desconectar bowden y empujar de arriba
  hacia abajo con Allen/broca 1.5 mm. Revisar que gire el ventilador del hotend (posible heat creep).
- Al reinstalar la boquilla: apretar EN CALIENTE y repetir prueba de hoja en el centro (debe rozar a +0.15).
  Regla: si la hoja roza a Z más alto, BAJAR H; si más bajo, SUBIR H.
- Para PLA: cama 60 °C, boquilla ~210 °C, ventilador de capa desde capa 2-3. Re-laminar la caja como PLA.
- Homing dentro de archivos sigue fallando (torre X). Hacer G28 aparte. Pendiente revisar switch/cable X.
- Subidas grandes por WiFi pueden fallar sin aviso: verificar tamaño con rr_filelist.
- 2026-11-22: el ABANICO DEL DISIPADOR está en FAN2 (P2), termostático H1 T45. La línea "M106 P2 S0 H-1" al final de config.g lo DESACTIVABA (causa del heat creep/atasco): eliminada. FAN1 sin uso. Capa = P0. IP ahora <IP-de-la-Duet>.
- 2026-11-22: boquilla reapretada (entró más). Hoja rozaba a Z −0.30 en el centro (frío, cama ~60). H 396.260→396.710 (M500). Sensor HE280 ya funciona: repetible ±0.02, zona caja plana según sensor (contradice hoja de ayer en atrás-derecha).
- Verificado H396.710: hoja roza a +0.15 en el centro.
- Esquina atrás-derecha (60,85) con hoja roza a +0.15 = igual que centro. El sensor tenía razón; la medición de ayer estaba mal (bloque flojo). heightmap.csv puesto en ceros (respaldo del viejo: sd-backup/heightmap.csv.esquina-baja-2026-11-21).
- 2026-11-22 esquinas caja con hoja (H396.710, centro +0.15): (60,85) +0.15 · (−60,85) +0.05 · (60,−70) +0.30 · (−60,−70) +0.25. heightmap.csv rehecho (valor = roce − 0.15).
- Capa de prueba 1: líneas planas/anchas con crestas en 3 de 4 cuadros (boquilla baja + relleno encimado 0.9/1.0). H 396.710→396.660 (sube boquilla 0.05). Prueba 2 con relleno a 1.0 mm.
- caja_150_pla.gcode: PLA 210/60, sin G28, G29 S1, FAN0 80% desde capa 3 (Z1.2), brim 12. Est. ~5h33m.
- 2026-11-22: caja PLA pausada sola en capa 3 por falla de calentador: faltaba la FUNDA DE SILICÓN del bloque + ventilador capa 80% + G10 S235 en capa 2 (bug del script). Funda puesta, boquilla 210, FAN0 50%: estable. Reanudada. caja_150_pla.gcode local corregido (G10 S210, FAN0 50%).

## Cierre 2026-11-22
- Caja PLA terminada: base plana, sólida. Detalles: hilos, raspones en piso interior, marcas de pegamento abajo. Ver INICIO-RAPIDO.md para pendientes.
- H final 396.660. heightmap manual activo. FAN2 = disipador. IP <IP-de-la-Duet>.
