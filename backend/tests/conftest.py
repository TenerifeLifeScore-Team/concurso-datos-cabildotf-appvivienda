import json
from pathlib import Path

import geopandas as gpd
import pytest
from fastapi.testclient import TestClient
from shapely.geometry import Point, Polygon

from backend.app.config import ConfiguracionAplicacion
from backend.app.main import crear_app
from lifescore_core.ports.proveedor_resumen_ia import SolicitudResumen

LATITUD_CONSULTA = 28.3
LONGITUD_CONSULTA = -16.55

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


class ProveedorResumenFalso:
    def __init__(self) -> None:
        self.solicitudes: list[SolicitudResumen] = []

    def generar_resumen(self, solicitud: SolicitudResumen) -> str:
        self.solicitudes.append(solicitud)
        return "Resumen de prueba."


@pytest.fixture
def proveedor_falso() -> ProveedorResumenFalso:
    return ProveedorResumenFalso()


@pytest.fixture
def directorio_datos(tmp_path: Path) -> Path:
    _escribir_configuracion(tmp_path)
    _escribir_hexagonos(tmp_path)
    _escribir_puntos(tmp_path)
    return tmp_path


@pytest.fixture
def configuracion(directorio_datos: Path) -> ConfiguracionAplicacion:
    return ConfiguracionAplicacion(
        directorio_datos=directorio_datos,
        origenes_cors=("*",),
        clave_api_groq=None,
        modelo_resumen="modelo-falso",
    )


@pytest.fixture
def cliente(configuracion: ConfiguracionAplicacion, proveedor_falso: ProveedorResumenFalso):
    aplicacion = crear_app(configuracion, proveedor_resumen=proveedor_falso)
    with TestClient(aplicacion) as clientehttp:
        yield clientehttp


def _escribir_configuracion(directorio: Path) -> None:
    (directorio / "diccionario_config.json").write_text(
        json.dumps(CONFIGURACION_EJEMPLO, ensure_ascii=False),
        encoding="utf-8",
    )


def _escribir_hexagonos(directorio: Path) -> None:
    tabla = gpd.GeoDataFrame(
        {"hex_id": ["h1"], "sat_farmacia": [1.0], "sat_bar": [0.0]},
        geometry=[
            Polygon(
                [
                    (LONGITUD_CONSULTA - 0.01, LATITUD_CONSULTA - 0.01),
                    (LONGITUD_CONSULTA + 0.01, LATITUD_CONSULTA - 0.01),
                    (LONGITUD_CONSULTA + 0.01, LATITUD_CONSULTA + 0.01),
                    (LONGITUD_CONSULTA - 0.01, LATITUD_CONSULTA + 0.01),
                ]
            )
        ],
        crs="EPSG:4326",
    )
    tabla.to_file(directorio / "tabla_saturada_suavizada.geojson", driver="GeoJSON")


def _escribir_puntos(directorio: Path) -> None:
    puntos = gpd.GeoDataFrame(
        {"actividad": ["farmacia", "bar"]},
        geometry=[
            Point(LONGITUD_CONSULTA, LATITUD_CONSULTA),
            Point(LONGITUD_CONSULTA - 0.01, LATITUD_CONSULTA + 0.01),
        ],
        crs="EPSG:4326",
    )
    puntos.to_file(directorio / "puntos_maestros.geojson", driver="GeoJSON")
