
from collections import deque
import time

cola_gasolinera = deque()

cola_gasolinera.append("Vehículo 01 - Nissan Versa")
cola_gasolinera.append("Vehículo 02 - Chevrolet Aveo")
cola_gasolinera.append("Vehículo 03 - Volkswagen Jetta")
cola_gasolinera.append("Vehículo 04 - Ford Ranger")

print("Vehículos en la fila de la gasolinería:")

for vehiculo in cola_gasolinera:
    print(" -", vehiculo)

print("Iniciando despacho de combustible")

while len(cola_gasolinera) > 0:
    vehiculo = cola_gasolinera.popleft()

    print("Llamando a la bomba:", vehiculo)

    time.sleep(1)

    print("Carga de combustible finalizada:", vehiculo)
    print("(Vehículos restantes en la fila:",
          len(cola_gasolinera), ")")

print("\nTodos los vehículos han sido atendidos. Fila vacía.")
