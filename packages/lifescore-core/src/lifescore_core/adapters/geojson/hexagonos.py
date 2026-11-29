from pathlib import Path

import geopandas as gpd

from lifescore_core.domain.models.tabla_hexagonos import TablaHexagonos
from lifescore_core.ports.repositorio_hexagonos import RepositorioHexagonos

PREFIJO_COLUMNA_SATURADA = "sat_"
COLUMNA_IDENTIFICADOR = "hex_id"
VALOR_SIN_DATOS = 0.0


class RepositorioHexagonosGeoJSON(RepositorioHexagonos):
    def __init__(self, ruta: Path) -> None:
        tabla = gpd.read_file(ruta)
        self._identificadores = tabla[COLUMNA_IDENTIFICADOR].astype(str).to_numpy()
        columnas_saturadas = [
            columna for columna in tabla.columns if columna.startswith(PREFIJO_COLUMNA_SATURADA)
        ]
        self._valores = {
            columna[len(PREFIJO_COLUMNA_SATURADA) :]: (
                tabla[columna].fillna(VALOR_SIN_DATOS).to_numpy(dtype=float)
            )
            for columna in columnas_saturadas
        }

    def obtener_columnas_hexagonos(self) -> TablaHexagonos:
        return TablaHexagonos(
            identificadores=self._identificadores,
            valores_por_actividad=self._valores,
        )
