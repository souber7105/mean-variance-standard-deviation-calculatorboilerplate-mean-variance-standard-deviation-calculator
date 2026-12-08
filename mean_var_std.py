import numpy as np


def calculate(numbers):

    # 1. Validar la cantidad de elementos
    if len(numbers) != 9:
        raise ValueError("List must contain nine numbers.")

    # 2. Convertir la lista en una matriz de 3 x 3
    matrix = np.array(numbers).reshape(3, 3)

    # 3. Calcular la media
    mean = [
        np.mean(matrix, axis=0).tolist(),
        np.mean(matrix, axis=1).tolist(),
        np.mean(matrix).item()
    ]

    # 4. Calcular la varianza
    variance = [
        np.var(matrix, axis=0).tolist(),
        np.var(matrix, axis=1).tolist(),
        np.var(matrix).item()
    ]

    # 5. Calcular la desviación estándar
    standard_deviation = [
        np.std(matrix, axis=0).tolist(),
        np.std(matrix, axis=1).tolist(),
        np.std(matrix).item()
    ]

    # 6. Calcular los valores máximos
    maximum = [
        np.max(matrix, axis=0).tolist(),
        np.max(matrix, axis=1).tolist(),
        np.max(matrix).item()
    ]

    # 7. Calcular los valores mínimos
    minimum = [
        np.min(matrix, axis=0).tolist(),
        np.min(matrix, axis=1).tolist(),
        np.min(matrix).item()
    ]

    # 8. Calcular las sumas
    total = [
        np.sum(matrix, axis=0).tolist(),
        np.sum(matrix, axis=1).tolist(),
        np.sum(matrix).item()
    ]

    # 9. Construir el diccionario de resultados
    calculations = {
        'mean': mean,
        'variance': variance,
        'standard deviation': standard_deviation,
        'max': maximum,
        'min': minimum,
        'sum': total
    }

    # 10. Devolver los resultados
    return calculations