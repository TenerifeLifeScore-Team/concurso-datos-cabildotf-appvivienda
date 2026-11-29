from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray


@dataclass(frozen=True)
class PuntosProyectados:
    coordenadas_metros: NDArray[np.floating]
    actividades: NDArray[np.str_]

    def __len__(self) -> int:
        return len(self.actividades)
