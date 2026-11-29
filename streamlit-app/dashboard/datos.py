import os
from pathlib import Path

import geopandas as gpd
import streamlit as st

from dashboard.adapters.geocodificacion.geocodificador_nominatim import (
    GeocodificadorNominatim,
)
from lifescore_core.adapters.geojson.configuracion import cargar_configuracion
from lifescore_core.adapters.geojson.hexagonos import RepositorioHexagonosGeoJSON
from lifescore_core.adapters.geojson.puntos_interes import RepositorioPuntosInteresGeoJSON
from lifescore_core.domain.models.actividad_config import ActividadConfig

RAIZ_STREAMLIT = Path(__file__).resolve().parents[1]
DIRECTORIO_DATOS_POR_DEFECTO = RAIZ_STREAMLIT / "data"

FICHERO_CONFIGURACION = "diccionario_config.json"
FICHERO_HEXAGONOS = "tabla_saturada_suavizada.geojson"
FICHERO_PUNTOS_INTERES = "puntos_maestros.geojson"

AGENTE_GEOCODIFICADOR = "Tenerife_LifeScore_App"


def directorio_datos() -> Path:
    return Path(os.getenv("DIRECTORIO_DATOS") or DIRECTORIO_DATOS_POR_DEFECTO)


@st.cache_resource
def cargar_configuraciones() -> dict[str, ActividadConfig]:
    return cargar_configuracion(directorio_datos() / FICHERO_CONFIGURACION)


@st.cache_resource
def cargar_repositorio_hexagonos() -> RepositorioHexagonosGeoJSON:
    return RepositorioHexagonosGeoJSON(directorio_datos() / FICHERO_HEXAGONOS)


@st.cache_resource
def cargar_repositorio_puntos() -> RepositorioPuntosInteresGeoJSON:
    return RepositorioPuntosInteresGeoJSON(directorio_datos() / FICHERO_PUNTOS_INTERES)


@st.cache_resource
def cargar_geometrias_hexagonos() -> gpd.GeoDataFrame:
    tabla = gpd.read_file(directorio_datos() / FICHERO_HEXAGONOS)
    return tabla[["hex_id", "geometry"]]


@st.cache_resource
def geocodificador() -> GeocodificadorNominatim:
    return GeocodificadorNominatim(agente=AGENTE_GEOCODIFICADOR)
