from collections.abc import Iterable

import geopandas as gpd
import pandas as pd

COLUMNA_TIPO = "tipo"
COLUMNA_ACTIVIDAD = "actividad"
COLUMNA_GEOMETRIA = "geometry"
CRS_GEOGRAFICO = "EPSG:4326"
CRS_METRICO = "EPSG:32628"


def unificar_puntos(capas: Iterable[gpd.GeoDataFrame]) -> gpd.GeoDataFrame:
    preparadas = [
        capa[[COLUMNA_TIPO, COLUMNA_GEOMETRIA]].rename(columns={COLUMNA_TIPO: COLUMNA_ACTIVIDAD})
        for capa in capas
    ]
    unificado = gpd.GeoDataFrame(pd.concat(preparadas, ignore_index=True))
    if unificado.crs is None:
        unificado = unificado.set_crs(CRS_GEOGRAFICO)
    if unificado.crs != CRS_METRICO:
        unificado = unificado.to_crs(CRS_METRICO)
    return unificado
