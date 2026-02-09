# pylint: disable=invalid-name
"""
Programa: computeStatistics.py
Descripción: Calcula estadísticas descriptivas usando fórmulas poblacionales.
Cumple con PEP-8 y escribe resultados en archivo y consola.
"""
import sys
import time


def read_file(filename):
    """Lee el archivo y retorna una lista de números válidos."""
    data = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                # Se limpia la línea y se intenta convertir a float
                cleaned_line = line.strip()
                if not cleaned_line:
                    continue
                try:
                    number = float(cleaned_line)
                    data.append(number)
                except ValueError:
                    print(f"Dato inválido ignorado: {cleaned_line}")
    except FileNotFoundError:
        print(f"Error: El archivo '{filename}' no existe.")
        sys.exit(1)
    return data


def calculate_mean(data):
    """Calcula la media aritmética."""
    if not data:
        return 0.0
    return sum(data) / len(data)


def calculate_median(data):
    """Calcula la mediana."""
    if not data:
        return 0.0
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2

    if n % 2 == 1:
        return sorted_data[mid]
    return (sorted_data[mid - 1] + sorted_data[mid]) / 2.0


def calculate_mode(data):
    """Calcula la moda."""
    if not data:
        return "N/A"
    frequency = {}
    for item in data:
        frequency[item] = frequency.get(item, 0) + 1

    max_freq = max(frequency.values())
    if max_freq == 1:
        return "#N/A"  # Según formato de Excel/Errata para sin moda

    modes = [k for k, v in frequency.items() if v == max_freq]

    if len(modes) == 1:
        return modes[0]
    return f"{modes[0]} (Múltiples)" # O retornar el primero según preferencia


def calculate_population_variance_std(data, mean):
    """Calcula varianza y desviación estándar POBLACIONAL (dividiendo entre N)."""
    if not data:
        return 0.0, 0.0

    # Varianza Poblacional
    variance = sum((x - mean) ** 2 for x in data) / len(data)
    std_dev = variance ** 0.5

    return variance, std_dev


def main():
    """Función principal."""
    if len(sys.argv) < 2:
        print("Uso: python computeStatistics.py archivo_datos.txt")
        sys.exit(1)

    start_time = time.time()
    filename = sys.argv[1]
    data = read_file(filename)

    if not data:
        print("No se encontraron datos numéricos válidos.")
        sys.exit(1)

    mean_val = calculate_mean(data)
    median_val = calculate_median(data)
    mode_val = calculate_mode(data)
    var_val, std_val = calculate_population_variance_std(data, mean_val)

    elapsed = time.time() - start_time

    # Formato coincidente con Requirements
    output_lines = [
        f"Archivo: {filename}",
        f"Conteo: {len(data)}",
        f"Media: {mean_val}",
        f"Mediana: {median_val}",
        f"Moda: {mode_val}",
        f"Desv. Estándar (Poblacional): {std_val}",
        f"Varianza (Poblacional): {var_val}",
        f"Tiempo: {elapsed:.6f} seg"
    ]

    result_str = "\n".join(output_lines)

    # Salida a consola
    print(result_str)

    # Salida a archivo (en carpeta results si se ejecuta desde source)
    # Ajusta la ruta "../results/" si ejecutas desde 'source'
    try:
        with open("StatisticsResults.txt", "w", encoding='utf-8') as out_file:
            out_file.write(result_str)
        print("\nResultados guardados en StatisticsResults.txt")
    except IOError as e:
        print(f"Error escribiendo archivo: {e}")


if __name__ == "__main__":
    main()
