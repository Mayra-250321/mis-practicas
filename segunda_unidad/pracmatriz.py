import numpy as np
A = np.array([[10, 15], 
              [20, 5]])
B = np.array([[5, 12], 
              [15, 8]])

total_productos = A + B

ingreso_total = total_productos * 50

print("Total de productos vendidos (Sábado + Domingo):")
print(total_productos)
print("\nIngreso total en pesos (a 50 pesos por producto):")
print(ingreso_total)