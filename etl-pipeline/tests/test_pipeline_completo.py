import json

from etl.aplicacion.pipeline import ejecutar_pipeline
from etl.config import (
    FICHERO_CONFIGURACION,
    FICHERO_GRID,
    FICHERO_PUNTOS_INTERES,
    FICHERO_TABLA_MAESTRA,
    FICHERO_TABLA_SATURADA,
    FICHERO_TABLA_SATURADA_SUAVIZADA,
)


def test_pipeline_genera_todos_los_ficheros_procesados(rutas_pipeline):
    ejecutar_pipeline(rutas_pipeline)

    for nombre in (
        FICHERO_GRID,
        FICHERO_CONFIGURACION,
        FICHERO_PUNTOS_INTERES,
        FICHERO_TABLA_MAESTRA,
        FICHERO_TABLA_SATURADA,
        FICHERO_TABLA_SATURADA_SUAVIZADA,
    ):
        assert (rutas_pipeline.directorio_procesado / nombre).exists(), nombre


def test_pipeline_replica_los_ficheros_a_cada_aplicacion(rutas_pipeline):
    ejecutar_pipeline(rutas_pipeline)

    movil = rutas_pipeline.destinos_por_fichero[FICHERO_GRID][0]
    backend = rutas_pipeline.destinos_por_fichero[FICHERO_CONFIGURACION][0]
    streamlit = rutas_pipeline.destinos_por_fichero[FICHERO_PUNTOS_INTERES][0]

    assert (movil / FICHERO_GRID).exists()
    assert (backend / FICHERO_CONFIGURACION).exists()
    assert (streamlit / FICHERO_PUNTOS_INTERES).exists()
    assert (streamlit / FICHERO_TABLA_SATURADA_SUAVIZADA).exists()


def test_diccionario_generado_refleja_las_reglas_del_excel(rutas_pipeline):
    ejecutar_pipeline(rutas_pipeline)

    ruta_diccionario = rutas_pipeline.directorio_procesado / FICHERO_CONFIGURACION
    configuraciones = json.loads(ruta_diccionario.read_text(encoding="utf-8"))

    assert configuraciones["farmacia"] == {
        "macro_categoria": "Servicios básicos",
        "grupo_slider": "Salud vital",
        "peso": 9.0,
        "limite": 3.0,
        "nombre_ui": "Farmacias",
    }
    assert configuraciones["mascotas"]["macro_categoria"] == "Ocio y estilo de vida"


def test_tabla_suavizada_incluye_las_columnas_saturadas(rutas_pipeline):
    import geopandas as gpd

    ejecutar_pipeline(rutas_pipeline)

    suavizada = gpd.read_file(
        rutas_pipeline.directorio_procesado / FICHERO_TABLA_SATURADA_SUAVIZADA
    )

    assert "hex_id" in suavizada.columns
    assert any(columna.startswith("sat_") for columna in suavizada.columns)
    assert len(suavizada) > 0
