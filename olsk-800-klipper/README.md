# Adaptacion Klipper para OLSK 800³

Config base: `firmware/Klipper/printer_data/config/printer.cfg` del repo OLSK V3.
Valores originales (1000×1000×1300) -> adaptados a 800×800×800.

## Cambios clave

| Parametro | V3 original (1m³) | 800³ | Ubicacion |
|---|---|---|---|
| `[stepper_x] position_endstop / position_max` | 1028.1 | **808.1** | printer.cfg |
| `[stepper_y] position_endstop / position_max` | 1041 | **808.1** | printer.cfg |
| `[stepper_z] position_max` | 1300 | **800** | printer.cfg |
| `[safe_z_home] home_xy_position` | 500,500 | **400,400** | printer.cfg |
| `[quad_gantry_level] gantry_corners` | -171.5,-143.8 / 1188.5,1227.8 | recalcular (ver abajo) | printer.cfg |
| `[quad_gantry_level] points` | 10,10 10,960 960,960 960,10 | 10,10 10,790 790,790 790,10 | printer.cfg |
| `[bed_mesh] zero_reference_position` | 500,500 | **400,400** | printer.cfg |
| `[bed_mesh] mesh_min / mesh_max` | 50,50 / 950,950 | **30,30 / 770,770** | printer.cfg |
| `probe_count` | 10,10 | 7,7 (suficiente en 800) | printer.cfg |

## Gantry corners (ajuste fino)

Los corners del V3 están medidos para el frame de 1m³. Para el 800³ deben
re-calibrarse empíricamente: mover el cabezal hasta cada esquina, ajustar
hasta que el nozzle toque la cama en los 4 puntos, y anotar las coordenadas.
Valores de arranque estimados (resta 200mm en X e Y a los originales):

```
gantry_corners:
    28.484, 56.221
    988.483, 1027.828
```

Verificar con `QUAD_GANTRY_LEVEL` y ajustar.

## Nota sobre la placa

El config original es para **BTT Octopus Pro (stm32f429xx)**. La cotizacion
usa **Octopus V1.1 (stm32f446)** por economia -> los pines de steppers,
drivers y heaters cambian. Usa como base el pinout oficial de BTT para
Octopus V1.1 (sample config de Klipper en `config/printer-btt-octopus-11.cfg`)
y mapea: X=MOTOR0, Y=MOTOR1, Z0=MOTOR2_1, Z1=MOTOR4, Z2=MOTOR3, Z3=MOTOR5,
E0=MOTOR6, heater de cama en H2/H3/H4 segun SSR, HB en los puertos de heater.

El archivo `printer-800.cfg` de esta carpeta es la plantilla de *dimensiones*;
ajusta pines segun la placa real antes de flashear.

## Drivers

V3 usa DM860T (4x Z) + DM556T (X/Y/E). En Octopus V1.1 los drivers van en
sockets, con microstepping configurado por DIP en la placa (en el V3 se usa
configuracion 128x via SPI/step+dir). El config usa `microsteps: 128` (X/Y)
y `32` (Z). Si usas DM556T/DM860T como controladores step+dir externos
(como el V3 original), conectalos a los pines step/dir de la Octopus y deja
los sockets sin driver.
