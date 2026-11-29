from collections.abc import Iterable

import geopandas as gpd
import pandas as pd

COLUMNA_IDENTIFICADOR = "hex_id"
COLUMNA_TIPO = "tipo"
COLUMNA_CONTEO = "cantidad"
PREFIJO_CONTEO = "q_"
CRS_GEOGRAFICO = "EPSG:4326"


def contar_puntos_por_hexagono(
    grid: gpd.GeoDataFrame,
    capas: Iterable[gpd.GeoDataFrame],
) -> gpd.GeoDataFrame:
    rejilla = grid.to_crs(CRS_GEOGRAFICO)[[COLUMNA_IDENTIFICADOR, "geometry"]]
    cruces = []
    for capa in capas:
        puntos = capa.to_crs(CRS_GEOGRAFICO)
        cruzados = gpd.sjoin(puntos, rejilla, how="inner", predicate="within")
        if "index_right" in cruzados.columns:
            cruzados = cruzados.drop(columns=["index_right"])
        cruces.append(cruzados)

    if not cruces:
        raise ValueError("No se ha procesado ninguna capa de puntos.")

    df_global = pd.concat(cruces, ignore_index=True)
    conteos = (
        df_global.groupby([COLUMNA_IDENTIFICADOR, COLUMNA_TIPO])
        .size()
        .reset_index(name=COLUMNA_CONTEO)
    )
    pivote = conteos.pivot(
        index=COLUMNA_IDENTIFICADOR, columns=COLUMNA_TIPO, values=COLUMNA_CONTEO
    ).fillna(0)
    pivote.columns = [f"{PREFIJO_CONTEO}{columna}" for columna in pivote.columns]
    pivote = pivote.reset_index()

    tabla = rejilla.merge(pivote, on=COLUMNA_IDENTIFICADOR, how="left")
    columnas_conteo = [columna for columna in tabla.columns if columna.startswith(PREFIJO_CONTEO)]
    tabla[columnas_conteo] = tabla[columnas_conteo].fillna(0)
    return tabla
