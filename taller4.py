# O(n)
def obtener_elemento(lista):
    return lista[0]


mi_lista = [10, 20, 30, 40, 50]


resultado1 = obtener_elemento(mi_lista)


print(resultado1)  

# O(n log n)
def algoritmo_2(n):
 for i in range(n):
    print(i)

mi_rango = 101

resultado2 = algoritmo_2(mi_rango)

# O(n²))
def algoritmo_3(n1, n2):
 for i in range(n1):
    for j in range(n2):
        print(i, j)
 

mi_rango1 = 200
mi_rango2 = 400

resultado3 = algoritmo_3(mi_rango1, mi_rango2)


import time
import timeit

def medir_tiempo(func, *args, **kwargs):
    """
    Mide el tiempo de ejecución de cualquier función
    """
    inicio = time.perf_counter()
    resultado = func(*args, **kwargs)
    fin = time.perf_counter()
    tiempo = fin - inicio
    return resultado, tiempo

# ============================================
# ALGORITMO 1: Obtener primer elemento
# ============================================
def obtener_elemento(lista):
    return lista[0]

# ============================================
# ALGORITMO 2: Bucle simple
# ============================================
def algoritmo_2(n):
    for i in range(n):
        pass  # Solo iteramos, no imprimimos para no afectar la medición

# ============================================
# ALGORITMO 3: Bucles anidados
# ============================================
def algoritmo_3(n1, n2):
    contador = 0
    for i in range(n1):
        for j in range(n2):
            contador += 1
    return contador

# ============================================
# Medir todos los algoritmos
# ============================================
print("=" * 50)
print("MEDICIÓN DE TIEMPOS DE EJECUCIÓN")
print("=" * 50)

# Algoritmo 1
lista_prueba = list(range(1000))
resultado1, tiempo1 = medir_tiempo(obtener_elemento, lista_prueba)
print(f"Algoritmo 1 (obtener elemento): {tiempo1:.10f} segundos")
print(f"  Resultado: {resultado1}")

# Algoritmo 2
n2 = 1000
resultado2, tiempo2 = medir_tiempo(algoritmo_2, n2)
print(f"\nAlgoritmo 2 (bucle simple n={n2}): {tiempo2:.6f} segundos")

# Algoritmo 3
n3_1, n3_2 = 1000, 1500  # 1,000,000 iteraciones
resultado3, tiempo3 = medir_tiempo(algoritmo_3, n3_1, n3_2)
print(f"\nAlgoritmo 3 (bucles anidados {n3_1}x{n3_2}): {tiempo3:.6f} segundos")
print(f"  Total iteraciones: {resultado3}") 