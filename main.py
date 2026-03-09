# 1. Crear la matriz 3x4 inicializada en 0 (asientos libres)
# Damian Ortega#
asientos = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]

# 2. Pedir al usuario los datos
print("--- Reserva de Asientos Cine ---")
fila = int(input("Ingrese fila (0 a 2): "))
columna = int(input("Ingrese columna (0 a 3): "))

# Validar que la posición exista para evitar errores
if 0 <= fila <= 2 and 0 <= columna <= 3:
    # 3. Marcar el asiento como reservado
    asientos[fila][columna] = 1
    print(f"\nAsiento [{fila}][{columna}] reservado con éxito.")
else:
    print("\nError: Posición fuera de rango.")

# 4. Mostrar la matriz completa en formato tabla
print("\nEstado de la sala:")
for i in range(3):
    for j in range(4):
        # Imprime el valor seguido de un espacio para que parezca tabla
        print(asientos[i][j], end=" ")
    print() # Salto de línea al terminar cada fila