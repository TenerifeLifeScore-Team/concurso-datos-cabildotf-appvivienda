from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class SolicitudResumen:
    contexto: str
    puntuacion: float
    instruccion_tono: str


class ProveedorResumenIA(Protocol):
    def generar_resumen(self, solicitud: SolicitudResumen) -> str: ...
