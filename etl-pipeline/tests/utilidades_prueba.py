from pathlib import Path

import geopandas as gpd
import pandas as pd
from etl.config import (
    FICHERO_MUNICIPIOS,
    FICHERO_REGLAS,
)
from shapely.geometry import Point, Polygon

FILA_TITULO = ["", "Título", "", "", "", ""]
FILA_CABECERA = ["", "grupo", "actividad", "peso", "limite", "nombre_web"]
FILA_EXCLUIDA = ["", "Salud vital", "", "", "", ""]


def crear_municipios() -> gpd.GeoDataFrame:
    return gpd.GeoDataFrame(
        {"NOMBRE": ["Municipio de prueba"]},
        geometry=[
            Polygon(
                [
                    (-16.6, 28.2),
                    (-16.5, 28.2),
                    (-16.5, 28.4),
                    (-16.6, 28.4),
                ]
            )
        ],
        crs="EPSG:4326",
    )


def crear_capa_puntos(tipos: list[str], coordenadas: list[tuple]) -> gpd.GeoDataFrame:
    return gpd.GeoDataFrame(
        {"tipo": tipos},
        geometry=[Point(lon, lat) for lon, lat in coordenadas],
        crs="EPSG:4326",
    )


def crear_hexagonos(identificadores: list[str], geometrias: list) -> gpd.GeoDataFrame:
    return gpd.GeoDataFrame(
        {"hex_id": identificadores},
        geometry=geometrias,
        crs="EPSG:4326",
    )


def crear_cuadrado(x_min: float, y_min: float, tamano: float = 0.01) -> Polygon:
    return Polygon(
        [
            (x_min, y_min),
            (x_min + tamano, y_min),
            (x_min + tamano, y_min + tamano),
            (x_min, y_min + tamano),
        ]
    )


def preparar_entradas(directorio: Path) -> dict[str, Path]:
    directorio_raw = directorio / "data-raw"
    directorio_limpio = directorio / "data-clean"
    directorio_recursos = directorio / "resources"
    directorio_procesado = directorio / "data-processed"
    for subdirectorio in (
        directorio_raw,
        directorio_limpio,
        directorio_recursos,
        directorio_procesado,
    ):
        subdirectorio.mkdir(parents=True, exist_ok=True)

    crear_municipios().to_file(directorio_raw / FICHERO_MUNICIPIOS, driver="GeoJSON")
    _escribir_reglas(directorio_recursos / FICHERO_REGLAS)
    _escribir_capa_limpia(directorio_limpio / "salud.geojson", "farmacia")
    _escribir_capa_limpia(directorio_limpio / "comercio.geojson", "bar")

    return {
        "ruta_municipios": directorio_raw / FICHERO_MUNICIPIOS,
        "ruta_reglas": directorio_recursos / FICHERO_REGLAS,
        "directorio_limpio": directorio_limpio,
        "directorio_procesado": directorio_procesado,
    }


def _escribir_reglas(ruta: Path) -> None:
    hoja_salud = pd.DataFrame(
        [
            FILA_TITULO,
            FILA_CABECERA,
            FILA_EXCLUIDA,
            ["", "Salud vital", "farmacia", 9, 3, "Farmacias"],
            [None, None, "servicios hospitalarios", 10, 1, None],
        ]
    )
    hoja_ocio = pd.DataFrame(
        [
            FILA_TITULO,
            FILA_CABECERA,
            FILA_EXCLUIDA,
            ["", "Ocio, Hobbies y Tecnología", "mascotas", 5, 2, "Mascotas"],
        ]
    )
    with pd.ExcelWriter(ruta) as escritor:
        hoja_salud.to_excel(escritor, sheet_name="Salud", index=False, header=False)
        hoja_ocio.to_excel(escritor, sheet_name="Ocio", index=False, header=False)


def _escribir_capa_limpia(ruta: Path, tipo: str) -> None:
    capa = gpd.GeoDataFrame(
        {"tipo": [tipo, tipo], "nombre": ["uno", "dos"]},
        geometry=[Point(-16.55, 28.3), Point(-16.54, 28.31)],
        crs="EPSG:4326",
    )
    capa.to_file(ruta, driver="GeoJSON")
