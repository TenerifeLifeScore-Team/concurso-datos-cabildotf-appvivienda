from pathlib import Path
from typing import Protocol

import geopandas as gpd
import pandas as pd


class LectorGeoJSON(Protocol):
    def leer(self, ruta: Path) -> gpd.GeoDataFrame: ...


class EscritorGeoJSON(Protocol):
    def escribir(self, tabla: gpd.GeoDataFrame, ruta: Path) -> None: ...


class LectorReglas(Protocol):
    def leer_hojas(self, ruta: Path) -> dict[str, pd.DataFrame]: ...
