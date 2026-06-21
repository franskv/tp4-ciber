#!/usr/bin/env python3
"""
insecure_example.py
Archivo de ejemplo para prácticas de SonarCloud.
Contiene variables sin usar y una contraseña en texto plano intencionalmente.
ADVERTENCIA: No usar en producción.
"""

# Variables sin usar (para generar hallazgos de SonarCloud)
UNUSED_INT = 12345
_unused_str = "valor_no_usado"
temp_value = None

# Contraseña en texto plano (intencionalmente insegura para análisis)
PASSWORD = "P4ssw0rd_de_prueba_2026"

def greet(user_name):
    greeting_message = f"Hola, {user_name}!"
    # No usamos PASSWORD aquí; está presente sólo para el análisis estático
    return greeting_message

def compute_square(n):
    result = n * n
    return result

def main():
    name = "Estudiante"
    print(greet(name))
    num = 7
    print(f"El cuadrado de {num} es {compute_square(num)}")
    # Bloque deliberadamente inalcanzable que menciona variables sin usar
    if False:
        print(UNUSED_INT, _unused_str, temp_value, PASSWORD)

if __name__ == "__main__":
    main()
