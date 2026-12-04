"""Consulta simulada de registros Phocos MPPT (Tarea 3, UNAD)."""

# Adaptación del script de Nixon Fabian Villamizar Vera, Tarea 3.
# Los valores provienen del ejercicio; no son consignas de hardware.
mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        # Valor del ejercicio pendiente de validación técnica.
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}

nombres_registro = {
    "0x10": "Voltaje del Arreglo FV",
    "0x11": "Corriente de Carga de Batería",
    "0x15": "Estado del Relevador de Salida",
}

MAX_CONSULTAS = 5


def normalizar_direccion(texto):
    """Normaliza una entrada hexadecimal."""
    try:
        return f"0x{int(texto, 16):02x}"
    except ValueError:
        return None


def buscar_por_nombre(texto):
    """Busca la dirección de un registro por su nombre."""
    for direccion, nombre in nombres_registro.items():
        if nombre.lower() == texto.lower():
            return direccion
    return None


def consultar_registro(entrada):
    """Consulta por dirección o por nombre, sin provocar KeyError."""
    entrada = entrada.strip()
    direccion = normalizar_direccion(entrada)
    registro = mppt_phocos.get(direccion, {})
    if not registro:
        direccion = buscar_por_nombre(entrada)
        registro = mppt_phocos.get(direccion, {})
    return direccion, registro


def main():
    """Ejecuta el menú de consultas de la Tarea 3."""
    print("=== Consulta Segura - Registros Phocos MPPT ===")
    print("Escribe una dirección hexadecimal (ej. 0x10) o un nombre.")
    print("Escribe 'salir' para terminar.\n")
    for consulta in range(1, MAX_CONSULTAS + 1):
        entrada = input(f"Consulta {consulta} de {MAX_CONSULTAS}: ").strip()
        if entrada.lower() == "salir":
            print("Saliendo del sistema de consultas...")
            break
        direccion, registro = consultar_registro(entrada)
        if registro:
            nombre = nombres_registro.get(direccion, "")
            print(f"\n[Registro {direccion} - {nombre}]")
            for campo, valor in registro.items():
                print(f" {campo}: {valor}")
            print("-" * 40)
        else:
            print(f"Advertencia: registro '{entrada}' no encontrado.\n")
    else:
        print("Se alcanzó el límite máximo de consultas permitidas.")
    print("Fin del programa.")


if __name__ == "__main__":
    main()
