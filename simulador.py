# --- USO EN PYTHON ---
# (Tal como lo pide el título del taller)

import random

# -----------------------------------------------------------------
# 1. Incertidumbre y Probabilidad
# -----------------------------------------------------------------
print("--- 1. Simulación de Probabilidad (Dado) ---")

# Simular 10 tiradas de un dado
tiradas = [random.randint(1, 6) for _ in range(10)]
print("Tiradas:", tiradas)

# Calcular probabilidad de obtener un número mayor a 4 (sacar 5 o 6)
exitos = sum(1 for t in tiradas if t > 4)
probabilidad = exitos / len(tiradas)

print(f"Veces que salió >4: {exitos}")
print(f"Probabilidad estimada: {probabilidad:.2f}")


# -----------------------------------------------------------------
# 2. Funciones de Pertenencia (Triangular)
# -----------------------------------------------------------------
print("\n--- 2. Función de Pertenencia (Triangular) ---")

def triangular(x, a, b, c):
    """
    Función de pertenencia triangular.
    a: inicio de la base
    b: punto central (grado 1)
    c: fin de la base
    """
    # Si está fuera de la base del triángulo
    if x <= a or x >= c:
        return 0.0
    # Si está en la rampa de subida
    elif a < x < b:
        return (x - a) / (b - a)
    # Si está en la rampa de bajada (o es el pico b)
    elif b <= x < c:
        return (c - x) / (c - b)

# Ejemplo: temperatura cálida en [15, 25, 35]
temperatura = 25
puntos_calida = [15, 25, 35]
grado = triangular(temperatura, puntos_calida[0], puntos_calida[1], puntos_calida[2])

print(f"Grado de pertenencia de {temperatura}°C a 'cálida': {grado:.2f}")


# -----------------------------------------------------------------
# 3. Defuzificación por Método del Centroide
# -----------------------------------------------------------------
print("\n--- 3. Defuzificación (Método del Centroide) ---")

# Valores y sus grados de pertenencia
valores = [10, 20, 30]
grados = [0.2, 0.5, 0.8]

print(f"Valores: {valores}")
print(f"Grados de pertenencia: {grados}")

# --- Aquí está el código resuelto ---

# Fórmula del centroide: (Σ μ(x) * x) / (Σ μ(x))
# zip() nos permite iterar sobre grados y valores al mismo tiempo
numerador = sum(g * v for g, v in zip(grados, valores))
denominador = sum(grados)
centroide = numerador / denominador

# --- Fin del código resuelto ---

print(f"Valor defuzificado (centroide): {centroide:.2f}")