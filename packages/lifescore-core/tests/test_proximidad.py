import numpy as np
import pytest

from lifescore_core.domain.scoring.proximidad import factores_proximidad


@pytest.mark.parametrize(
    ("distancia", "factor_esperado"),
    [
        (0.0, 1.2),
        (150.0, 1.2),
        (151.0, 0.8),
        (500.0, 0.8),
        (501.0, 0.5),
        (1000.0, 0.5),
        (1001.0, 0.25),
        (2500.0, 0.25),
        (2501.0, 0.1),
        (5000.0, 0.1),
        (5001.0, 0.0),
    ],
)
def test_factor_proximidad_en_las_fronteras_de_cada_banda(distancia, factor_esperado):
    factores = factores_proximidad(np.array([distancia]))

    assert factores[0] == factor_esperado


def test_factores_proximidad_devuelve_un_factor_por_distancia():
    distancias = np.array([100.0, 400.0, 900.0, 6000.0])

    factores = factores_proximidad(distancias)

    assert np.allclose(factores, [1.2, 0.8, 0.5, 0.0])
