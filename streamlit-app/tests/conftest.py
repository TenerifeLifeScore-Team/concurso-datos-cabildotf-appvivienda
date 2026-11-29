from pathlib import Path

import geopandas as gpd
import pytest
import streamlit as st
from shapely.geometry import Point, Polygon
from streamlit.testing.v1 import AppTest

RAIZ_TESTS = Path(__file__).resolve().parent
RUTA_MAIN = RAIZ_TESTS.parent / "main.py"

LATITUD = 28.3
LONGITUD = -16.55

CONFIGURACION_EJEMPLO = {
    "farmacia": {
        "macro_categoria": "Servicios",
        "grupo_slider": "Salud vital",
        "peso": 1.0,
        "limite": 1.0,
        "nombre_ui": "Farmacias",
    },
    "bar": {
        "macro_categoria": "Ocio",
        "grupo_slider": "Bares",
        "peso": 1.0,
        "limite": 1.0,
        "nombre_ui": "Bares",
    },
}


@pytest.fixture
def directorio_datos(tmp_path: Path) -> Path:
    (tmp_path / "diccionario_config.json").write_text(
        __import__("json").dumps(CONFIGURACION_EJEMPLO, ensure_ascii=False),
        encoding="utf-8",
    )
    tabla = gpd.GeoDataFrame(
        {"hex_id": ["h1"], "sat_farmacia": [1.0], "sat_bar": [0.0]},
        geometry=[
            Polygon(
                [
                    (LONGITUD - 0.01, LATITUD - 0.01),
                    (LONGITUD + 0.01, LATITUD - 0.01),
                    (LONGITUD + 0.01, LATITUD + 0.01),
                    (LONGITUD - 0.01, LATITUD + 0.01),
                ]
            )
        ],
        crs="EPSG:4326",
    )
    tabla.to_file(tmp_path / "tabla_saturada_suavizada.geojson", driver="GeoJSON")
    puntos = gpd.GeoDataFrame(
        {"actividad": ["farmacia", "bar"]},
        geometry=[Point(LONGITUD, LATITUD), Point(LONGITUD - 0.01, LATITUD + 0.01)],
        crs="EPSG:4326",
    )
    puntos.to_file(tmp_path / "puntos_maestros.geojson", driver="GeoJSON")
    return tmp_path


@pytest.fixture
def app_streamlit(directorio_datos: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("DIRECTORIO_DATOS", str(directorio_datos))
    st.cache_resource.clear()
    aplicacion = AppTest.from_file(str(RUTA_MAIN), default_timeout=60)
    yield aplicacion
    st.cache_resource.clear()
