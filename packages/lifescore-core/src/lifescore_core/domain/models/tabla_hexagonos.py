from collections.abc import Mapping
from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray


@dataclass(frozen=True)
class TablaHexagonos:
    identificadores: NDArray[np.str_]
    valores_por_actividad: Mapping[str, NDArray[np.floating]]
