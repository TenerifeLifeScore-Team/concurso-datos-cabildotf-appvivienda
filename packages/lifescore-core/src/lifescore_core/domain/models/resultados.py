from collections.abc import Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class PuntuacionHexagono:
    identificador: str
    puntuacion: float
    color: str


@dataclass(frozen=True)
class ResultadoPunto:
    puntuacion: float
    conteo_efectivo: Mapping[str, float]
