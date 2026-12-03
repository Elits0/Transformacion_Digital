def calcular_promedio(numeros):
    """Calcula la media aritmética de una lista de números.

    Args:
        numeros (list): Lista de valores numéricos.

    Returns:
        float: Promedio de los valores.

    Raises:
        ValueError: Si la lista está vacía.
    """
    if not numeros:
        raise ValueError("La lista no puede estar vacía.")

    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    # Ejemplo de uso de la función.
    datos = [10, 20, 30, 40, 50]
    print("Promedio:", calcular_promedio(datos))
