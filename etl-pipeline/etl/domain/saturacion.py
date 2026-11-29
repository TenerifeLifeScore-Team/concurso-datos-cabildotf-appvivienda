from collections.abc import Mapping

import geopandas as gpd
import pandas as pd

from lifescore_core.domain.models.actividad_config import ActividadConfig
from lifescore_core.domain.scoring.agregacion import saturar

PREFIJO_CONTEO = "q_"
PREFIJO_SATURADO = "sat_"
COLUMNA_GEOMETRIA = "geometry"


def aplicar_saturacion(
    tabla: gpd.GeoDataFrame,
    configuraciones: Mapping[str, ActividadConfig],
) -> tuple[gpd.GeoDataFrame, list[str]]:
    columnas_conteo = [columna for columna in tabla.columns if columna.startswith(PREFIJO_CONTEO)]
    nuevas_columnas: dict[str, pd.Series] = {}
    sin_limite: list[str] = []
    for columna in columnas_conteo:
        actividad = columna[len(PREFIJO_CONTEO) :]
        configuracion = configuraciones.get(actividad)
        saturada = f"{PREFIJO_SATURADO}{actividad}"
        if configuracion is None:
            sin_limite.append(actividad)
            nuevas_columnas[saturada] = tabla[columna]
        else:
            nuevas_columnas[saturada] = saturar(tabla[columna], configuracion.limite)

    resultado = pd.concat([tabla, pd.DataFrame(nuevas_columnas)], axis=1)
    return gpd.GeoDataFrame(resultado, geometry=COLUMNA_GEOMETRIA, crs=tabla.crs), sin_limite
