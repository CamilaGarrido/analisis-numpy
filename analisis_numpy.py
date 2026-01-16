import numpy as np

print("=" * 60)
print("ANÁLISIS DE DATOS FINANCIEROS UTILIZANDO NUMPY")
print("=" * 60)

# Creación de un array NumPy con precios de acciones simulados
precios = np.array([
    [100, 102, 101, 105, 107],
    [50, 51, 49, 52, 53],
    [200, 198, 202, 205, 207],
    [80, 82, 81, 83, 85],
    [120, 118, 119, 121, 122]
])

print("\nMATRIZ DE PRECIOS (Acciones x Días)")
print(precios)

# --------------------------------------------------
# Análisis estadístico
# --------------------------------------------------
print("\n" + "-" * 60)
print("ESTADÍSTICAS DESCRIPTIVAS POR ACCIÓN")
print("-" * 60)

promedio = np.mean(precios, axis=1)
maximo = np.max(precios, axis=1)
minimo = np.min(precios, axis=1)

print("Promedio por acción:")
print(promedio)

print("\nValor máximo por acción:")
print(maximo)

print("\nValor mínimo por acción:")
print(minimo)

# --------------------------------------------------
# Variación porcentual
# --------------------------------------------------
print("\n" + "-" * 60)
print("VARIACIÓN PORCENTUAL DIARIA")
print("-" * 60)

variacion_porcentual = np.diff(precios, axis=1) / precios[:, :-1] * 100
print(variacion_porcentual)

# --------------------------------------------------
# Funciones matemáticas
# --------------------------------------------------
print("\n" + "-" * 60)
print("APLICACIÓN DE FUNCIONES MATEMÁTICAS")
print("-" * 60)

print("Logaritmo natural de los precios:")
print(np.round(np.log(precios), 3))

print("\nExponencial escalada de los precios:")
print(np.round(np.exp(precios / 100), 3))

print("\nPrecios normalizados:")
normalizados = (precios - precios.min()) / (precios.max() - precios.min())
print(np.round(normalizados, 3))

# --------------------------------------------------
# Indexación avanzada
# --------------------------------------------------
print("\n" + "-" * 60)
print("INDEXACIÓN AVANZADA")
print("-" * 60)

precio_especifico = precios[1, 3]
print("Precio de la segunda acción en el cuarto día:")
print(precio_especifico)

# --------------------------------------------------
# Broadcasting
# --------------------------------------------------
print("\n" + "-" * 60)
print("USO DE BROADCASTING")
print("-" * 60)

factor_incremento = 1.02
precios_ajustados = precios * factor_incremento

print("Precios ajustados con incremento del 2%:")
print(np.round(precios_ajustados, 2))

# --------------------------------------------------
# Comparación sin NumPy
# --------------------------------------------------
print("\n" + "-" * 60)
print("COMPARACIÓN CON MÉTODOS TRADICIONALES (SIN NUMPY)")
print("-" * 60)

promedios_tradicionales = []
for fila in precios.tolist():
    promedio = sum(fila) / len(fila)
    promedios_tradicionales.append(promedio)

print("Promedios calculados con listas y bucles:")
print(promedios_tradicionales)

print("\nPromedios calculados con NumPy:")
print(np.mean(precios, axis=1))

print("\n" + "=" * 60)
print("FIN DEL ANÁLISIS")
print("=" * 60)