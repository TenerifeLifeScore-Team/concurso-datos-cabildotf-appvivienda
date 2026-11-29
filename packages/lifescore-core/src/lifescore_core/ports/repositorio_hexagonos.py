from typing import Protocol

from lifescore_core.domain.models.tabla_hexagonos import TablaHexagonos


class RepositorioHexagonos(Protocol):
    def obtener_columnas_hexagonos(self) -> TablaHexagonos: ...
