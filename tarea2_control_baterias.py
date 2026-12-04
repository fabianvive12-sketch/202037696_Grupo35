"""Simulación del banco de baterías (Tarea 2, escenario 5)."""

# Adaptado del código ejecutado en la página 7 del informe de Tarea 2.
# Los voltajes son simulados: no se conectan directamente al INA219.
VOLTAJE_MINIMO = 21.0
VOLTAJE_FLOTACION_MAXIMO = 27.5
VOLTAJE_CRITICO = 30.0
MAX_CICLOS = 20


def evaluar_voltaje(voltios):
    """Devuelve el mensaje, voltaje simulado siguiente y continuidad."""
    if voltios > VOLTAJE_CRITICO:
        mensaje = "PELIGRO: Sobretensión extrema. Fusible abierto."
        return mensaje, voltios, False
    if voltios < VOLTAJE_MINIMO:
        mensaje = "Protección: Desconexión de carga por descarga"
        return mensaje, voltios + 1, True
    if voltios <= VOLTAJE_FLOTACION_MAXIMO:
        mensaje = "Protección: Sistema operativo en flotación"
        return mensaje, voltios + 0.2, True
    return "Protección: Disipador térmico activado", voltios - 1.5, True


def simular_baterias(voltios=24.0):
    """Ejecuta el monitoreo con un límite de 20 ciclos."""
    chequeo_baterias = True
    ciclos = 0
    while chequeo_baterias and ciclos < MAX_CICLOS:
        mensaje, voltios, chequeo_baterias = evaluar_voltaje(voltios)
        print(f"Ciclo {ciclos + 1:02d}: {mensaje}")
        ciclos += 1
    print("Monitoreo finalizado.")
    return voltios, ciclos, chequeo_baterias


if __name__ == "__main__":
    simular_baterias()
