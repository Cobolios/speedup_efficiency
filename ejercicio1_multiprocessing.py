from multiprocessing import Pool
import numpy as np
import time

def mi_suma(datos):
    suma = 0
    for i in datos:
        suma += i
    return suma

N = 100_000_000

datos = np.random.randint(0, 10, N)

if __name__ == '__main__':
    tiempos = {}
    for NUM_CPUS in [1, 2, 4, 8]:
        datos_partidos = np.array_split(datos, NUM_CPUS)

        inicio = time.time()
        with Pool(processes=NUM_CPUS) as pool:
            resultados = pool.map(mi_suma, datos_partidos)
        fin = time.time()

        tiempo_total = fin - inicio
        tiempos[NUM_CPUS] = tiempo_total

        print(f"{NUM_CPUS} proceso(s) -> Suma: {sum(resultados)} | Tiempo: {tiempo_total:.4f}s")

    tiempo_base = tiempos[1]
    for n_proc in [2, 4, 8]:
        if n_proc in tiempos:
            speedup = tiempo_base / tiempos[n_proc]
            eficiencia = speedup / n_proc
            print(f"Speedup con {n_proc} proceso(s): {speedup:.4f}")
            print(f"Eficiencia con {n_proc} proceso(s): {eficiencia:.4f}")