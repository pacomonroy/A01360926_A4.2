# pylint: disable=invalid-name
"""
Programa: convertNumbers.py
Descripción: Convierte números a Binario y Hexadecimal.
Maneja negativos usando complemento a 2 de 32 bits.
"""
import sys
import time


def to_binary_32bit(number):
    """
    Convierte a binario. Si es negativo, usa complemento a 2 de 32 bits.
    """
    if number == 0:
        return "0"

    # Manejo de complemento a 2 para 32 bits
    if number < 0:
        number = (1 << 32) + number

    binary = ""
    num = number

    while num > 0:
        binary = str(num % 2) + binary
        num //= 2

    return binary if binary else "0"


def to_hex_32bit(number):
    """
    Convierte a hexadecimal. Si es negativo, usa complemento a 2 de 32 bits.
    """
    if number == 0:
        return "0"

    # Manejo de complemento a 2 para 32 bits para coincidir con Results.txt
    if number < 0:
        number = (1 << 32) + number

    hex_map = "0123456789ABCDEF"
    hex_str = ""
    num = number

    while num > 0:
        remainder = num % 16
        hex_str = hex_map[remainder] + hex_str
        num //= 16

    return hex_str if hex_str else "0"


def process_file(filename):
    """Procesa el archivo línea por línea."""
    results = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                clean_line = line.strip()
                if not clean_line:
                    continue
                try:
                    # Convertir a float primero por si hay decimales, luego a int
                    number = int(float(clean_line))

                    bin_val = to_binary_32bit(number)
                    hex_val = to_hex_32bit(number)

                    results.append(f"Número: {number}, Bin: {bin_val}, Hex: {hex_val}")
                except ValueError:
                    print(f"Dato inválido ignorado: {clean_line}")
    except FileNotFoundError:
        print(f"Error: Archivo '{filename}' no encontrado.")
        sys.exit(1)
    return results


def main():
    """Función principal."""
    if len(sys.argv) < 2:
        print("Uso: python convertNumbers.py archivo_datos.txt")
        sys.exit(1)

    start_time = time.time()
    filename = sys.argv[1]

    conversion_results = process_file(filename)

    elapsed = time.time() - start_time
    time_info = f"\nTiempo de ejecución: {elapsed:.6f} segundos"

    # Imprimir consola
    for line in conversion_results:
        print(line)
    print(time_info)

    # Guardar archivo
    try:
        with open("ConvertionResults.txt", "w", encoding='utf-8') as f:
            for line in conversion_results:
                f.write(line + "\n")
            f.write(time_info)
        print("\nResultados guardados en ConvertionResults.txt")
    except IOError as e:
        print(f"Error guardando archivo: {e}")


if __name__ == "__main__":
    main()
