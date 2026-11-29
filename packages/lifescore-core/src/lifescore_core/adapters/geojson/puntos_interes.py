from pathlib import Path

import geopandas as gpd
import numpy as np
from numpy.typing import NDArray

from lifescore_core.domain.models.puntos_proyectados import PuntosProyectados
from lifescore_core.ports.repositorio_puntos_interes import RepositorioPuntosInteres

CRS_METRICO = "EPSG:32628"
CRS_GEOGRAFICO = "EPSG:4326"
COLUMNA_ACTIVIDAD = "actividad"


class RepositorioPuntosInteresGeoJSON(RepositorioPuntosInteres):
    def __init__(self, ruta: Path) -> None:
        puntos = gpd.read_file(ruta)
        if puntos.crs is None:
            puntos = puntos.set_crs(CRS_METRICO)
        elif puntos.crs != CRS_METRICO:
            puntos = puntos.to_crs(CRS_METRICO)
        self._coordenadas = np.column_stack([puntos.geometry.x, puntos.geometry.y])
        self._actividades = puntos[COLUMNA_ACTIVIDAD].astype(str).to_numpy()

    def obtener_puntos_proyectados(self) -> PuntosProyectados:
        return PuntosProyectados(
            coordenadas_metros=self._coordenadas,
            actividades=self._actividades,
        )

    def proyectar_punto(self, latitud: float, longitud: float) -> NDArray[np.floating]:
        punto = gpd.GeoSeries(
            gpd.points_from_xy([longitud], [latitud]),
            crs=CRS_GEOGRAFICO,
        ).to_crs(CRS_METRICO)
        return np.array([punto.x.iloc[0], punto.y.iloc[0]])
