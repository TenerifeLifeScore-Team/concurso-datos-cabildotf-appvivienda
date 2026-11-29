from pathlib import Path

import geopandas as gpd

from etl.ports.lectura import EscritorGeoJSON, LectorGeoJSON

FORMATO_GEOJSON = "GeoJSON"


class LectorGeoJSONFichero(LectorGeoJSON):
    def leer(self, ruta: Path) -> gpd.GeoDataFrame:
        return gpd.read_file(ruta)


class EscritorGeoJSONFichero(EscritorGeoJSON):
    def escribir(self, tabla: gpd.GeoDataFrame, ruta: Path) -> None:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        tabla.to_file(ruta, driver=FORMATO_GEOJSON)
