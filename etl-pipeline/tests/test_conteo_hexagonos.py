import pytest
from etl.domain.conteo_hexagonos import contar_puntos_por_hexagono
from utilidades_prueba import (
    crear_capa_puntos,
    crear_cuadrado,
    crear_hexagonos,
)


def _grid_dos_hexagonos():
    return crear_hexagonos(
        ["h1", "h2"],
        [crear_cuadrado(-16.56, 28.29), crear_cuadrado(-16.55, 28.29)],
    )


def test_cuenta_puntos_por_hexagono_y_actividad():
    grid = _grid_dos_hexagonos()
    capa = crear_capa_puntos(
        ["farmacia", "farmacia", "bar"],
        [(-16.555, 28.295), (-16.552, 28.296), (-16.545, 28.295)],
    )

    tabla = contar_puntos_por_hexagono(grid, [capa])

    fila_h1 = tabla[tabla["hex_id"] == "h1"].iloc[0]
    fila_h2 = tabla[tabla["hex_id"] == "h2"].iloc[0]
    assert fila_h1["q_farmacia"] == 2
    assert fila_h1["q_bar"] == 0
    assert fila_h2["q_bar"] == 1
    assert fila_h2["q_farmacia"] == 0


def test_puntos_fuera_del_grid_no_se_cuentan():
    grid = crear_hexagonos(["h1"], [crear_cuadrado(-16.56, 28.29)])
    capa = crear_capa_puntos(
        ["farmacia", "farmacia"],
        [(-16.555, 28.295), (-10.0, 40.0)],
    )

    tabla = contar_puntos_por_hexagono(grid, [capa])

    assert tabla["q_farmacia"].sum() == 1


def test_sin_capas_lanza_error():
    grid = crear_hexagonos(["h1"], [crear_cuadrado(-16.56, 28.29)])

    with pytest.raises(ValueError):
        contar_puntos_por_hexagono(grid, [])
