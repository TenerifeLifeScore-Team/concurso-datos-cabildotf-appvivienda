import numpy as np
from numpy.typing import NDArray

BANDAS_PROXIMIDAD_METROS: tuple[tuple[float, float], ...] = (
    (150.0, 1.2),
    (500.0, 0.8),
    (1000.0, 0.5),
    (2500.0, 0.25),
    (5000.0, 0.1),
)


def factores_proximidad(distancias_metros: NDArray[np.floating]) -> NDArray[np.floating]:
    condiciones = [
        distancias_metros <= distancia_maxima for distancia_maxima, _ in BANDAS_PROXIMIDAD_METROS
    ]
    factores = [factor for _, factor in BANDAS_PROXIMIDAD_METROS]
    return np.select(condiciones, factores, default=0.0)
