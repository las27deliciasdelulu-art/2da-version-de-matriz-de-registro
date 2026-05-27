# Daniel Eduardo Guevara Felantana
# Grupo: 213022
# Configuración de constantes
LIMITE_HORAS_ESTANDAR = 40
LIMITE_JORNADA_PARCIAL = 30

def procesar_jornadas(matriz):
    """
    Calcula horas semanales, valida datos y clasifica según rendimiento.
    """
    print(f"\n{'Nombre':<10} | {'Total Horas':<12} | {'Clasificación'}")
    print("-" * 45)
    
    for fila in matriz:
        nombre = fila[0]
        horas = fila[1:]
        
        # Validación: asegurar que las horas sean números
        if not all(isinstance(h, (int, float)) for h in horas):
            print(f"{nombre:<10} | {'Error':<12} | Datos inválidos")
            continue
            
        total = sum(horas)
        
        # Lógica de clasificación
        if total > LIMITE_HORAS_ESTANDAR:
            clasificacion = "Sobretiempo"
        elif total < LIMITE_JORNADA_PARCIAL:
            clasificacion = "Jornada Parcial"
        else:
            clasificacion = "Horario Estándar"
            
        print(f"{nombre:<10} | {total:<12} | {clasificacion}")

def registrar_empleados():
    """
    Permite al usuario registrar empleados y sus horas trabajadas.
    """
    empleados = []
    
    while True:
        nombre = input("Ingrese el nombre del empleado (o 'salir' para terminar): ")
        if nombre.lower() == 'salir':
            break
            
        horas = []
        for dia in ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]:
            while True:
                try:
                    hora = float(input(f"Ingrese horas trabajadas el {dia}: "))
                    horas.append(hora)
                    break
                except ValueError:
                    print("Por favor, ingrese un número válido.")
        
        empleados.append([nombre] + horas)
    
    return empleados

if __name__ == "__main__":
    print("Registro de horas trabajadas por empleados")
    empleados_registrados = registrar_empleados()
    procesar_jornadas(empleados_registrados)
