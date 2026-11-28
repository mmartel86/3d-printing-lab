; homedelta.g - homing delta Rostock MAX v3.2
G91                              ; relativo
G1 H1 X460 Y460 Z460 F1000       ; subir los 3 carros hasta tocar switches
G1 H2 X-5 Y-5 Z-5 F1500          ; bajar 5mm
G1 H1 X10 Y10 Z10 F300           ; volver a tocar lento (precision)
G90                              ; absoluto
G1 Z390 F3000                    ; bajar un poco desde el tope
