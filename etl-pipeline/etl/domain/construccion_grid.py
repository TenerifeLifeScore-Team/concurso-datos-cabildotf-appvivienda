import geopandas as gpd
import numpy as np
from shapely.geometry import Polygon

CRS_METRICO = "EPSG:32628"
CRS_GEOGRAFICO = "EPSG:4326"
COLUMNA_MUNICIPIO_PREFERIDA = "NOMBRE"
MUNICIPIO_DESCONOCIDO = "Desconocido"
MARGEN_SOBRE_RADIO = 4.0
PREFIJO_IDENTIFICADOR = "HEX_"
LONGITUD_IDENTIFICADOR = 4


def construir_grid_hexagonal(
    municipios: gpd.GeoDataFrame,
    radio_metros: float = 500.0,
    porcentaje_tierra: float = 0.45,
) -> gpd.GeoDataFrame:
    municipios_utm = municipios.to_crs(CRS_METRICO)
    xmin, ymin, xmax, ymax = _limites_ampliados(municipios_utm, radio_metros)
    poligonos = _generar_poligonos(xmin, ymin, xmax, ymax, radio_metros)
    grid = gpd.GeoDataFrame({"geometry": poligonos}, crs=CRS_METRICO)

    isla = municipios_utm.dissolve().geometry.iloc[0]
    grid_toca_isla = grid[grid.intersects(isla)].copy()
    area_hexagono = grid_toca_isla.geometry.area.iloc[0]
    grid_toca_isla["area_tierra"] = grid_toca_isla.geometry.intersection(isla).area
    umbral_tierra = area_hexagono * porcentaje_tierra

    grid_final = grid_toca_isla[grid_toca_isla["area_tierra"] >= umbral_tierra]
    grid_final = grid_final[["geometry"]].reset_index(drop=True)
    grid_final["hex_id"] = [
        f"{PREFIJO_IDENTIFICADOR}{indice:0{LONGITUD_IDENTIFICADOR}d}"
        for indice in range(len(grid_final))
    ]
    grid_final = grid_final.to_crs(CRS_GEOGRAFICO)

    centroides = grid_final.geometry.centroid
    grid_final["centroide"] = [
        f"{round(latitud, 5)}, {round(longitud, 5)}"
        for longitud, latitud in zip(centroides.x, centroides.y, strict=True)
    ]
    grid_final["municipio"] = _asignar_municipios(
        grid_final, centroides, municipios.to_crs(CRS_GEOGRAFICO)
    )
    return grid_final[["hex_id", "municipio", "centroide", "geometry"]]


def _limites_ampliados(municipios_utm: gpd.GeoDataFrame, radio_metros: float) -> tuple:
    xmin, ymin, xmax, ymax = municipios_utm.total_bounds
    margen = radio_metros * MARGEN_SOBRE_RADIO
    return xmin - margen, ymin - margen, xmax + margen, ymax + margen


def _generar_poligonos(
    xmin: float,
    ymin: float,
    xmax: float,
    ymax: float,
    radio_metros: float,
) -> list[Polygon]:
    ancho = radio_metros * 2
    alto = np.sqrt(3) * radio_metros
    columnas = int((xmax - xmin) / (ancho * 0.75)) + 1
    filas = int((ymax - ymin) / alto) + 1

    poligonos = []
    for columna in range(columnas):
        x_centro = xmin + columna * ancho * 0.75
        for fila in range(filas):
            y_centro = ymin + fila * alto
            if columna % 2 == 1:
                y_centro += alto / 2
            poligonos.append(_hexagono(x_centro, y_centro, radio_metros))
    return poligonos


def _hexagono(x_centro: float, y_centro: float, radio_metros: float) -> Polygon:
    puntos = []
    for lado in range(6):
        angulo_radianes = np.pi / 180 * (60 * lado)
        puntos.append(
            (
                x_centro + radio_metros * np.cos(angulo_radianes),
                y_centro + radio_metros * np.sin(angulo_radianes),
            )
        )
    return Polygon(puntos)


def _asignar_municipios(
    grid: gpd.GeoDataFrame,
    centroides,
    municipios: gpd.GeoDataFrame,
) -> gpd.GeoSeries:
    columna_municipio = (
        COLUMNA_MUNICIPIO_PREFERIDA
        if COLUMNA_MUNICIPIO_PREFERIDA in municipios.columns
        else municipios.columns[0]
    )
    puntos_rejilla = grid.copy()
    puntos_rejilla["geometry"] = centroides
    cruce = gpd.sjoin(
        puntos_rejilla,
        municipios[["geometry", columna_municipio]],
        how="left",
        predicate="within",
    )
    cruce = cruce[~cruce.index.duplicated(keep="first")]
    return cruce[columna_municipio].fillna(MUNICIPIO_DESCONOCIDO)
