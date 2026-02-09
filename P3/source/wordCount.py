# pylint: disable=invalid-name
"""
Programa: wordCount.py
Descripción: Cuenta frecuencia de palabras.
Normaliza a minúsculas para coincidir con los ejemplos de resultados.
"""
import sys
import time


def get_word_frequencies(filename):
    """Lee el archivo y cuenta las palabras."""
    freqs = {}
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                # Separar por espacios
                words = line.strip().split()
                for word in words:
                    # Normalizar a minúsculas (según TC3.Results.txt)
                    clean_word = word.lower()
                    if clean_word:
                        freqs[clean_word] = freqs.get(clean_word, 0) + 1
    except FileNotFoundError:
        print(f"Error: Archivo '{filename}' no encontrado.")
        sys.exit(1)
    return freqs


def main():
    """Función principal."""
    if len(sys.argv) < 2:
        print("Uso: python wordCount.py archivo_datos.txt")
        sys.exit(1)

    start_time = time.time()
    filename = sys.argv[1]

    frequencies = get_word_frequencies(filename)

    # Ordenar resultados alfabéticamente (opcional, ayuda a la legibilidad)
    sorted_keys = sorted(frequencies.keys())

    elapsed = time.time() - start_time
    time_msg = f"Tiempo de ejecución: {elapsed:.6f} segundos"

    output_lines = []
    output_lines.append("Row Labels\tCount") # Cabecera estilo Excel del ejemplo

    for word in sorted_keys:
        line = f"{word}\t{frequencies[word]}"
        output_lines.append(line)
        print(line)

    print(f"\n{time_msg}")
    output_lines.append(f"\n{time_msg}")

    # Guardar resultados
    try:
        with open("WordCountResults.txt", "w", encoding='utf-8') as f:
            f.write("\n".join(output_lines))
        print("\nResultados guardados en WordCountResults.txt")
    except IOError as e:
        print(f"Error al guardar: {e}")


if __name__ == "__main__":
    main()
