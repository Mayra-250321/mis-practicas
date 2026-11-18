def factorial(n):
    # 1. Caso Base: La condición de parada
    if n == 0 or n == 1:
        return 1
    
    # 2. Caso Recursivo: La función se llama a sí misma
    else:
        return n * factorial(n - 1)

# Ejemplo de uso:
resultado = factorial(5)
print(f"El factorial de 5 es: {resultado}")