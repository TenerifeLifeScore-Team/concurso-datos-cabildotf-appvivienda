import pytest
from dashboard.logic.coordenadas import parsear_coordenadas


@pytest.mark.parametrize(
    ("texto", "esperado"),
    [
        ("28.4668, -16.2499", (28.4668, -16.2499)),
        ("(28.4668, -16.2499)", (28.4668, -16.2499)),
        ("  28.4,  -16.2  ", (28.4, -16.2)),
        ("-28.4, 16.2", (-28.4, 16.2)),
        ("28, -16", (28.0, -16.0)),
    ],
)
def test_texto_con_coordenadas_validas_se_parsea(texto, esperado):
    assert parsear_coordenadas(texto) == esperado


@pytest.mark.parametrize(
    "texto",
    [
        "Calle Castillo 10, Santa Cruz",
        "28.4668",
        "28.4668, -16.2499, 100",
        "",
        "lat, lon",
    ],
)
def test_texto_sin_coordenadas_devuelve_none(texto):
    assert parsear_coordenadas(texto) is None


@pytest.mark.parametrize(
    ("texto", "esperado"),
    [
        ("91, 0", None),
        ("-91, 0", None),
        ("0, 181", None),
        ("0, -181", None),
        ("90, 180", (90.0, 180.0)),
        ("-90, -180", (-90.0, -180.0)),
    ],
)
def test_coordenadas_fuera_de_rango_devuelve_none(texto, esperado):
    assert parsear_coordenadas(texto) == esperado
