"""
Título: RETO 7 - Sistema de Clasificacion de Fultbol
Fecha: 2026-11-26
Asignatura: Fundamentos de Programación
Docente: Sebastian Guerrero Alzate
Autores:
    - Laura Morales Valencia - 32238
    - Sebastian Orjuela Giraldo - 80095
    - Angello Salazar Vasco - 82924
"""

def leer_puntos_equipo(mensaje: str) -> int:
    while True:
        entrada: str = input(mensaje).strip()
        try:
            valor: int = int(entrada)
        except ValueError:
            print("Error: ingrese un número entero.")
            continue

        if valor < 0:
            print("Error: el valor no puede ser negativo.")
            continue
        return valor


def leer_nombre_equipo() -> str:
    nombre: str = ""
    while not nombre:
        nombre = input("Nombre del equipo: ").strip()
        if not nombre:
            print("Error: el nombre del equipo no puede estar desocupado.")
    return nombre


def leer_resultados() -> tuple[int, int, int]:
    ganados: int = leer_puntos_equipo("Partidos ganados: ")
    empatados: int = leer_puntos_equipo("Partidos empatados: ")
    perdidos: int = leer_puntos_equipo("Partidos perdidos: ")

    while ganados + empatados + perdidos == 0:
        print("Error: el equipo debe haber jugado al menos un partido.")
        ganados: int = leer_puntos_equipo("Partidos victoriosos: ")
        empatados: int = leer_puntos_equipo("Partidos empatados: ")
        perdidos: int = leer_puntos_equipo("Partidos perdidos: ")
    return ganados, empatados, perdidos


def leer_goles() -> tuple[int, int]:
    goles_favor: int = leer_puntos_equipo("Goles a favor: ")
    goles_contra: int = leer_puntos_equipo("Goles en contra: ")
    return goles_favor, goles_contra


def calcular_puntos(ganados: int, empatados: int) -> int:
    return ganados * 3 + empatados


def calcular_diferencia_goles(goles_favor: int, goles_contra: int) -> int:
    return goles_favor - goles_contra


def calcular_rendimiento(puntos: int, puntos_posibles: int) -> float:
    return puntos / puntos_posibles * 100


def clasificar_rendimiento(rendimiento: float) -> str:
    if rendimiento >= 70:
        return "Alto"
    if rendimiento >= 40:
        return "Medio"
    return "Bajo"


def mostrar_reporte(
    nombre: str,
    ganados: int,
    empatados: int,
    perdidos: int,
    goles_favor: int,
    goles_contra: int,
) -> None:
    partidos: int = ganados + empatados + perdidos
    puntos: int = calcular_puntos(ganados, empatados)
    puntos_posibles: int = partidos * 3
    diferencia_goles: int = calcular_diferencia_goles(goles_favor, goles_contra)
    rendimiento: float = calcular_rendimiento(puntos, puntos_posibles)
    clasificacion: str = clasificar_rendimiento(rendimiento)

    print("\n--- Reporte estadístico ---")
    print(f"Nombre del Equipo: {nombre}")
    print(f"Partidos jugados: {partidos}")
    print(f"Juegos maravillosos: {ganados}")
    print(f"Partidos empatados: {empatados}")
    print(f"Partidos llenos de fracasos: {perdidos}")
    print(f"Goles a favor: {goles_favor}")
    print(f"Goles en contra: {goles_contra}")
    print(f"Diferencia de goles: {diferencia_goles:+d}")
    print(f"Puntos obtenidos: {puntos} de {puntos_posibles}")
    print(f"Rendimiento: {rendimiento:.2f}%")
    print(f"Clasificación: {clasificacion}")


def main() -> None:
    nombre: str = leer_nombre_equipo()
    ganados: int
    empatados: int
    perdidos: int
    ganados, empatados, perdidos = leer_resultados()

    goles_favor: int
    goles_contra: int
    goles_favor, goles_contra = leer_goles()
    mostrar_reporte(
        nombre,
        ganados,
        empatados,
        perdidos,
        goles_favor,
        goles_contra,
    )


if __name__ == "__main__":
    main()
