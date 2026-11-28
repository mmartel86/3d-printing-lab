# Nota de adaptacion CAD: OLSK 800³

Fuente: carpeta `cad/` del repo (`.f3d` zips + `step/`). El CAD completo se
puede abrir en Fusion 360 (archivos `.f3d.zip.001/.002`) para reparametrizar.

## Estrategia

El diseno original usa medidas de 1000×1000×1300mm. Para el 800³ el cambio
es **escalar longitudes lineales** de perfiles, rieles, bandas y vigas,
manteniendo identica la geometria de las piezas (brackets, tensores, gantry
blocks, cinematic). NO usar escalado 3D (no multiplicar por 0.8 todo).

## Dimensiones a cambiar

| Componente | V3 (mm) | 800³ (mm) |
|---|---|---|
| Perfiles 40x80: columnas y vigas | (frame 1m³) | resta 200 en X e Y |
| Riel HGR15 / MGN12 (ejes X, Y) | ~1100 | ~1000 (corrida 800 + hardware) |
| Bandas GT3 3MGT-15 largas coreXY | ~3800 | ~3300 |
| Bandas Z 3MGT-15 verticales | ~2400 | ~2100 |
| Viga gantry frontal / trasera | 1000 / 950 | 800 / 750 |
| Vigas laterales del gantry | ~1100 | ~1000 |
| Rieles Z (HGR15) | 1100 | ~1000 (corrida 800) |
| Husillos/ejes Z (si aplica, KFL) | 10mm x 85mm | sin cambio (pieza) |
| Cama (V3 usa 4 pads 400x400) | 1000x1000 | 800x800 (misma solucion modular) |
| Plato caliente modulos | 4x 400x400 | 4x 400x400 (mismo) |
| Drag chains | 2x ~1500 | 2x ~1200 |

## Piezas que NO cambian (reutilizables tal cual)

- Gantry blocks, pulley holders, tensioners (impresos)
- Cinematic blocks y guias POM
- Extruder mount, hotend mount, ducto de fans
- Todos los brackets impresos de motor (motores, rieles)
- Soporte de cama impreso (spacers, aisladores)

## Piezas que hay que re-dibujar

- Placa de cama 800x800x8 (misma bolsa de corte)
- Vigas gantry (longitudes nuevas)
- Brackets metalicos de conexion (si la longitud del perfil cambia el paso
  de tornillos, se re-mueven los agujeros)

## Como hacerlo en Fusion 360

1. Descargar los `.f3d.zip.001/.002` y descomprimir los 2 en una carpeta.
2. Abrir en Fusion 360; debe reconstruir el archivo fusion.
3. Localizar los sketches con longitudes de perfil/riel y editar los valores
   (User Parameters si existen: `frame_x`, `frame_y`, `build_z`).
4. Regenerar y exportar STEP.

Si no quieres parametrizar, usa los STEP de `cad/step/` y edita los cuerpos
de perfil en el montaje (mover/estirar) - mas tedioso pero no requiere el
archivo fuente Fusion.
