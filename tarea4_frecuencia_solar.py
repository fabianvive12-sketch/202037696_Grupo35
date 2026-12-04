"""Validación simulada de frecuencia en inversores solares (Tarea 4)."""

# Algoritmo optimizado documentado por Nixon Fabian Villamizar Vera.
FRECUENCIA_MINIMA = 59.5
FRECUENCIA_MAXIMA = 60.5


def validar_frecuencia_red(frecuencias_nodo):
    """Valida las lecturas de frecuencia y emite alertas."""
    for frecuencia in frecuencias_nodo:
        if not (
            FRECUENCIA_MINIMA
            <= frecuencia
            <= FRECUENCIA_MAXIMA
        ):
            print(
                "DESFASE DETECTADO "
                "EN EL INVERSOR SOLAR"
            )
    # True indica que finalizó el recorrido, no que no hubo alertas.
    return True


historial_frecuencia = [
    60.1, 59.9, 60.0, 59.6, 60.4
] * 800


def main():
    """Ejecuta el diagnóstico temporal y la prueba funcional."""
    from time import process_time_ns

    inicio = process_time_ns()
    resultado = validar_frecuencia_red(historial_frecuencia)
    tiempo_ms = (process_time_ns() - inicio) / 1_000_000
    print(f"Lecturas procesadas: {len(historial_frecuencia)}")
    print(f"Recorrido completado: {resultado}")
    print(f"Tiempo de CPU en esta ejecución: {tiempo_ms:.6f} ms")
    print("Prueba funcional: se esperan dos alertas.")
    validar_frecuencia_red([59.4, 59.5, 60.0, 60.5, 60.6])


if __name__ == "__main__":
    main()
