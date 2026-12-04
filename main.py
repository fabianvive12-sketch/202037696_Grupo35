"""Proyecto Tarea 5: supervisión fotovoltaica simulada, UNAD."""

from contextlib import redirect_stdout
from io import StringIO

from tarea2_control_baterias import evaluar_voltaje, simular_baterias
from tarea3_registros_mppt import consultar_registro, nombres_registro
from tarea4_frecuencia_solar import main as diagnostico_frecuencia
from tarea4_frecuencia_solar import validar_frecuencia_red


def verificar_modulos():
    """Comprueba casos de prueba de los tres módulos sin hardware real."""
    assert evaluar_voltaje(20.0)[1:] == (21.0, True)
    assert evaluar_voltaje(21.0)[0].endswith("flotación")
    assert evaluar_voltaje(27.5)[0].endswith("flotación")
    assert evaluar_voltaje(28.0)[0].endswith("activado")
    assert evaluar_voltaje(30.0)[2] is True
    assert evaluar_voltaje(30.1)[2] is False
    with redirect_stdout(StringIO()):
        assert simular_baterias()[1] == 20
    assert consultar_registro("0X10")[1]["max_safe_value"] == 150.0
    assert consultar_registro("Corriente de Carga de Batería")[0] == "0x11"
    assert consultar_registro("0x15")[1]["system_flag"] is False
    assert consultar_registro("0x99")[1] == {}
    salida = StringIO()
    with redirect_stdout(salida):
        resultado = validar_frecuencia_red([59.4, 59.5, 60.5, 60.6])
    assert resultado is True
    assert salida.getvalue().count("DESFASE DETECTADO") == 2
    print("Pruebas de los tres módulos: OK")


def main():
    """Ejecuta las tres tareas desde un solo punto de entrada."""
    print("=== TAREA 5: SUPERVISIÓN SOLAR SIMULADA ===")
    print("\n1. Control del banco de baterías (INA219)")
    voltios, ciclos, activo = simular_baterias()
    print(f"Voltaje simulado final: {voltios:.2f} V; ciclos: {ciclos}")
    print(f"Sin parada por sobretensión extrema: {activo}")
    print("\n2. Consulta de registros Phocos MPPT")
    for entrada in ("0x10", "0x11", "0x15", "0x99"):
        direccion, registro = consultar_registro(entrada)
        if registro:
            print(f"{direccion}: {nombres_registro[direccion]}")
            for campo, valor in registro.items():
                print(f"  {campo}: {valor}")
        else:
            print(f"Registro {entrada} no encontrado.")
    print("\n3. Diagnóstico de frecuencia en inversores solares")
    diagnostico_frecuencia()
    print("\n4. Verificación funcional")
    verificar_modulos()
    print("Fin del sistema integrado (simulación).")


if __name__ == "__main__":
    main()
