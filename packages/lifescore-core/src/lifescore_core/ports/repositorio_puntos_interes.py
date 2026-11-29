from typing import Protocol

import numpy as np
from numpy.typing import NDArray

from lifescore_core.domain.models.puntos_proyectados import PuntosProyectados


class RepositorioPuntosInteres(Protocol):
    def obtener_puntos_proyectados(self) -> PuntosProyectados: ...

    def proyectar_punto(self, latitud: float, longitud: float) -> NDArray[np.floating]: ...
