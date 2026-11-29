from etl.domain.suavizado_espacial import aplicar_suavizado, calcular_vecindad
from utilidades_prueba import crear_cuadrado, crear_hexagonos


def _cadena_de_tres_hexagonos():
    return crear_hexagonos(
        ["a", "b", "c"],
        [
            crear_cuadrado(-16.58, 28.30),
            crear_cuadrado(-16.57, 28.30),
            crear_cuadrado(-16.56, 28.30),
        ],
    ).assign(sat_demo=[1.0, 2.0, 4.0])


def test_vecindad_detecta_quien_toca_a_quien():
    tabla = _cadena_de_tres_hexagonos()

    vecindad = calcular_vecindad(tabla)

    assert vecindad["a"] == {"b"}
    assert vecindad["b"] == {"a", "c"}
    assert vecindad["c"] == {"b"}


def test_suavizado_suma_anillos_con_sus_pesos():
    tabla = _cadena_de_tres_hexagonos()

    suavizada = aplicar_suavizado(tabla)

    valores = suavizada.set_index("hex_id")["sat_demo"]
    assert valores["a"] == 3.0
    assert valores["b"] == 4.5
    assert valores["c"] == 5.25


def test_suavizado_conserva_identificador_y_geometria():
    tabla = _cadena_de_tres_hexagonos()

    suavizada = aplicar_suavizado(tabla)

    assert list(suavizada["hex_id"]) == ["a", "b", "c"]
    assert suavizada.crs == tabla.crs
    assert len(suavizada) == 3
