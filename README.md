# Speedup y Eficiencia — Multiprocessing y Numpy

- Cristian Guaza (2372225)

## Ejecución

```bash
# Ejercicio 1
python ejercicio1_multiprocessing.py

# Ejercicio 2
python ejercicio2_multiprocessing.py

# Benchmark completo (5 ejecuciones por config, promedio recortado)
python benchmark.py
```

> Requiere: `numpy`, `threadpoolctl` (`pip install threadpoolctl`)

---

## Ejercicio 1 (N = 100 000 000)

| Procesos | Promedio  | Speedup | Eficiencia |
|----------|--------------|---------|------------|
| 1        | 6.3784       | —       | —          |
| 2        | 3.6498       | 1.7476  | 0.8738     |
| 4        | 2.1956       | 2.9051  | 0.7263     |
| 8        | 1.8262       | 3.4927  | 0.4366     |

---

## Ejercicio 2 — Suma de dos vectores con `numpy` y `threadpoolctl` (N = 10 000 000)

### Bucle `for` tradicional 

| Promedio |
|--------------|
| 1.9715       |

### Numpy con `threadpool_limits`

| Hilos | Promedio| Speedup | Eficiencia |
|-------|--------------|---------|------------|
| 1     | 0.0240       | —       | —          |
| 2     | 0.0086       | 2.7825  | 1.3913     |
| 4     | 0.0086       | 2.8093  | 0.7010     |
| 8     | 0.0077       | 3.1183  | 0.3898     |

### Bucle `for` vs numpy (1 hilo)

| Versión             | Tiempo promedio  |
|---------------------|---------------------|
| Bucle `for`         | 1.9715              |
| Numpy (1 hilo)      | 0.0240              |
| **Factor de mejora**| **82.15×**          |

---

## Observaciones y conclusiones

### Ejercicio 1
- Al usar 2 procesos en vez de 1, el speedup fue de **1.75×** y la eficiencia quedó en **87%**, así que en este caso casi todo el poder de los núcleos se aprovechó bastante bien.
- Al pasar a 4 procesos el speedup sube a **2.9×**, pero la eficiencia baja a **72%**, ya se empieza a notar el trabajo extra de repartir y juntar los datos entre procesos.
- Con 8 procesos la mejora ya casi no crece: el speedup es solo de **3.5×** y la eficiencia cae bastante hasta **43%**, así que en realidad la mitad de esos recursos se pierden solo en la comunicación. Básicamente, sumar más procesos no sirve mucho porque el bucle en Python puro no escala tan bien más allá de 4 procesos en este equipo.
- Y si vemos la diferencia entre usar 4 y 8 procesos, apenas hay un ahorro de tiempo de unos ~0.37 segundos. Eso muestra que el verdadero límite ahora lo pone la comunicación y la operaciones ligadas a `multiprocessing`, no tanto la CPU.

### Ejercicio 2
- Cuando numpy usa solo 1 hilo, la suma tarda **0.0240s**, mientras que hacerlo con el bucle `for` toma **1.9715s**. O sea, la forma vectorizada es unas **82×** veces más rápida, lo cual deja muy claro lo poderosas que son este tipo de operaciones, ya que numpy saca partido de instrucciones especiales del procesador y se olvida del bucle de Python.
- Si subimos el número de hilos de numpy a 2, 4 y 8, el tiempo apenas baja un poco más: los speedups son de **2.78×** (2 hilos), **2.81×** (4 hilos) y **3.12×** (8 hilos) en comparación con un solo hilo. Pero la eficiencia va bajando bastante rápido conforme sumamos hilos.
- Al sumar arrays tan grandes, lo que determina el tiempo es la velocidad con la que la memoria puede alimentar de datos al procesador. Aumentar la cantidad de hilos no ayuda mucho porque todos terminan esperando a que los datos lleguen desde la RAM; es decir, la limitación no está en el CPU, sino en la memoria.
- En resumen: lo que más ayuda en este problema es vectorizar el cálculo con numpy, no tanto aumentar los hilos. Usar numpy con 1 solo hilo ya es lo mejor para este tipo y tamaño de sumas.
