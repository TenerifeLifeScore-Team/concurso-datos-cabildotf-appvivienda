import json

import geopandas as gpd
import numpy as np
import pytest
from shapely.geometry import Point

from lifescore_core.adapters.geojson.configuracion import cargar_configuracion
from lifescore_core.adapters.geojson.hexagonos import RepositorioHexagonosGeoJSON
from lifescore_core.adapters.geojson.puntos_interes import RepositorioPuntosInteresGeoJSON

LATITUD_TENERIFE = 28.3
LONGITUD_TENERIFE = -16.55
X_ESPERADA_APROXIMADA = 348_014.0
Y_ESPERADA_APROXIMADA = 3_131_410.0


def test_cargar_configuracion_construye_modelos_desde_el_json(tmp_path):
    ruta = tmp_path / "diccionario_config.json"
    ruta.write_text(
        json.dumps(
            {
                "farmacia": {
                    "macro_categoria": "Servicios",
                    "grupo_slider": "Salud vital",
                    "peso": 9.0,
                    "limite": 3.0,
                    "nombre_ui": "Farmacias",
                },
                "comercio_sin_datos": {"peso": 5.0},
            }
        ),
        encoding="utf-8",
    )

    configuraciones = cargar_configuracion(ruta)

    farmacia = configuraciones["farmacia"]
    assert farmacia.macro_categoria == "Servicios"
    assert farmacia.grupo_slider == "Salud vital"
    assert farmacia.peso == 9.0
    assert farmacia.limite == 3.0
    assert farmacia.nombre_ui == "Farmacias"
    assert configuraciones["comercio_sin_datos"].grupo_slider == "Otros"
    assert configuraciones["comercio_sin_datos"].limite == 1.0


def test_repositorio_hexagonos_extrae_columnas_saturadas_sin_prefijo(tmp_path):
    ruta = _escribir_hexagonos(tmp_path, {"sat_farmacia": [1.0, 0.0]})

    repositorio = RepositorioHexagonosGeoJSON(ruta)
    tabla = repositorio.obtener_columnas_hexagonos()

    assert list(tabla.identificadores) == ["h1", "h2"]
    assert np.allclose(tabla.valores_por_actividad["farmacia"], [1.0, 0.0])
    assert "sat_farmacia" not in tabla.valores_por_actividad


def test_repositorio_hexagonos_rellena_valores_ausentes_con_cero(tmp_path):
    ruta = _escribir_hexagonos(tmp_path, {"sat_farmacia": [None, 1.0]})

    repositorio = RepositorioHexagonosGeoJSON(ruta)
    tabla = repositorio.obtener_columnas_hexagonos()

    assert np.allclose(tabla.valores_por_actividad["farmacia"], [0.0, 1.0])


def test_repositorio_puntos_proyecta_coordenadas_geograficas_a_metros(tmp_path):
    ruta = _escribir_puntos_4326(
        tmp_path,
        [
            (LONGITUD_TENERIFE, LATITUD_TENERIFE, "farmacia"),
            (LONGITUD_TENERIFE + 0.001, LATITUD_TENERIFE, "farmacia"),
        ],
    )

    repositorio = RepositorioPuntosInteresGeoJSON(ruta)
    puntos = repositorio.obtener_puntos_proyectados()

    assert len(puntos) == 2
    x_central, y_central = puntos.coordenadas_metros[0]
    assert x_central == pytest.approx(X_ESPERADA_APROXIMADA, abs=2000)
    assert y_central == pytest.approx(Y_ESPERADA_APROXIMADA, abs=2000)


def test_repositorio_puntos_conserva_coordenadas_en_crs_metrico(tmp_path):
    ruta = _escribir_puntos_32628(tmp_path)

    repositorio = RepositorioPuntosInteresGeoJSON(ruta)
    puntos = repositorio.obtener_puntos_proyectados()

    assert puntos.coordenadas_metros[0][0] == pytest.approx(371818.5, abs=0.01)
    assert puntos.coordenadas_metros[0][1] == pytest.approx(3150810.8, abs=0.01)


def test_proyectar_punto_coincide_con_las_coordenadas_almacenadas(tmp_path):
    ruta = _escribir_puntos_4326(
        tmp_path,
        [(LONGITUD_TENERIFE, LATITUD_TENERIFE, "farmacia")],
    )
    repositorio = RepositorioPuntosInteresGeoJSON(ruta)

    punto = repositorio.proyectar_punto(LATITUD_TENERIFE, LONGITUD_TENERIFE)

    almacenado = repositorio.obtener_puntos_proyectados().coordenadas_metros[0]
    assert np.allclose(punto, almacenado, atol=1e-6)


def test_proyectar_punto_distancia_entre_dos_puntos_es_correcta(tmp_path):
    ruta = _escribir_puntos_4326(
        tmp_path,
        [
            (LONGITUD_TENERIFE, LATITUD_TENERIFE, "farmacia"),
            (LONGITUD_TENERIFE + 0.001, LATITUD_TENERIFE, "bar"),
        ],
    )
    repositorio = RepositorioPuntosInteresGeoJSON(ruta)

    primero, segundo = repositorio.obtener_puntos_proyectados().coordenadas_metros
    distancia = float(np.linalg.norm(primero - segundo))

    assert distancia == pytest.approx(98.0, abs=2.0)


def _escribir_hexagonos(tmp_path, valores: dict[str, list]) -> object:
    filas = {}
    for columna, valores_columna in valores.items():
        filas[columna] = valores_columna
    tabla = gpd.GeoDataFrame(
        {"hex_id": ["h1", "h2"], **filas},
        geometry=[Point(0, 0), Point(1, 1)],
        crs="EPSG:4326",
    )
    ruta = tmp_path / "hexagonos.geojson"
    tabla.to_file(ruta, driver="GeoJSON")
    return ruta


def _escribir_puntos_4326(tmp_path, puntos: list[tuple[float, float, str]]) -> object:
    tabla = gpd.GeoDataFrame(
        {"actividad": [actividad for _, _, actividad in puntos]},
        geometry=[Point(lon, lat) for lon, lat, _ in puntos],
        crs="EPSG:4326",
    )
    ruta = tmp_path / "puntos.geojson"
    tabla.to_file(ruta, driver="GeoJSON")
    return ruta


def _escribir_puntos_32628(tmp_path) -> object:
    contenido = {
        "type": "FeatureCollection",
        "name": "puntos",
        "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:EPSG::32628"}},
        "features": [
            {
                "type": "Feature",
                "properties": {"actividad": "farmacia"},
                "geometry": {"type": "Point", "coordinates": [371818.5, 3150810.8]},
            }
        ],
    }
    ruta = tmp_path / "puntos_metricos.geojson"
    ruta.write_text(json.dumps(contenido), encoding="utf-8")
    return ruta
