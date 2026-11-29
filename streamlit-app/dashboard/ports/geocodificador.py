from typing import Protocol


class Geocodificador(Protocol):
    def obtener_coordenadas(self, texto: str) -> tuple[float, float] | None: ...
