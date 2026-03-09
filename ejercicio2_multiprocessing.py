from threadpoolctl import threadpool_limits
import numpy as np
import time

N = 10_000_000

vector_a = np.arange(N, dtype=np.float64)
vector_b = np.arange(N, dtype=np.float64)

# Suma con bucle for (referencia sin vectorización)
inicio = time.time()
suma = 0
for i in range(N):
    suma += vector_a[i] + vector_b[i]
tiempo_for = time.time() - inicio
print(f"Bucle for -> Suma: {suma} | Tiempo: {tiempo_for:.4f}s")

# Suma con numpy variando número de hilos
tiempos = {}
for num_hilos in [1, 2, 4, 8]:
    with threadpool_limits(limits=num_hilos, user_api='blas'):
        inicio = time.time()
        resultado = np.sum(vector_a + vector_b)
        tiempo = time.time() - inicio
    tiempos[num_hilos] = tiempo
    print(f"{num_hilos} hilo(s) numpy -> Suma: {resultado} | Tiempo: {tiempo:.4f}s")

tiempo_base = tiempos[1]
for n in [2, 4, 8]:
    speedup = tiempo_base / tiempos[n]
    eficiencia = speedup / n
    print(f"Speedup con {n} hilo(s): {speedup:.4f}")
    print(f"Eficiencia con {n} hilo(s): {eficiencia:.4f}")
