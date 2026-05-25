# -----------------------------------------------------------------
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 1: Evaluación de Compromiso de Sesiones de Cliente

def calcular_compromiso(duracion, clics):
    """
    Módulo (función) que aplica la lógica de negocio para clasificar
    el nivel de compromiso de una sesión.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def generar_informe(matriz_sesiones):
    """
    Módulo encargado de recorrer la matriz de datos y mostrar 
    el informe final listando el ID y su clasificación.
    """
    print("\n==============================================")
    print("      INFORME DE COMPROMISO DE CLIENTES       ")
    print("==============================================")
    print(f"{'ID Cliente':<15}{'Clasificación':<15}")
    print("----------------------------------------------")
    
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        
        clasificacion = calcular_compromiso(duracion, clics)
        
        print(f"{id_cliente:<15}{clasificacion:<15}")
        
    print("==============================================\n")


def main():
    """
    Función principal para inicializar los datos y ejecutar el programa.
    """
    sesiones = [
        ["C101", 200, 10],  # >180 y >8  -> Alto
        ["C102", 45, 5],    # <60        -> Bajo
        ["C103", 120, 5],   # Intermedio -> Medio
        ["C104", 190, 2],   # <3 clics   -> Bajo
        ["C105", 150, 9]    # Intermedio -> Medio
    ]
    generar_informe(sesiones)


# Punto de entrada del script
if __name__ == "__main__":
    main()