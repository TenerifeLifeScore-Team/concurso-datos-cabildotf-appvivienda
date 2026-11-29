import pytest

from lifescore_core.domain.scoring.paleta_colores import color_para_puntuacion


@pytest.mark.parametrize(
    ("puntuacion", "color_esperado"),
    [
        (0.0, "#ff3c3c"),
        (1.5, "#ffa000"),
        (4.0, "#ffdc00"),
        (7.0, "#32c850"),
        (10.0, "#006eff"),
    ],
)
def test_color_en_cada_parada_del_gradiente(puntuacion, color_esperado):
    assert color_para_puntuacion(puntuacion) == color_esperado


def test_color_interpolado_entre_paradas():
    assert color_para_puntuacion(0.75) == "#ff6e1e"


def test_color_fuera_del_rango_inferior_se_limita_al_rojo():
    assert color_para_puntuacion(-3.0) == "#ff3c3c"


def test_color_fuera_del_rango_superior_se_limita_al_azul():
    assert color_para_puntuacion(12.0) == "#006eff"
