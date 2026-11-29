import geopandas as gpd
from etl.domain.saturacion import aplicar_saturacion
from utilidades_prueba import crear_cuadrado, crear_hexagonos

from lifescore_core.domain.models.actividad_config import ActividadConfig


def _tabla_conteos() -> gpd.GeoDataFrame:
    return crear_hexagonos(["h1"], [crear_cuadrado(-16.56, 28.29)]).assign(
        q_farmacia=[5.0], q_bar=[1.0]
    )


def _configuraciones() -> dict[str, ActividadConfig]:
    return {
        "farmacia": ActividadConfig(
            clave="farmacia",
            macro_categoria="Servicios",
            grupo_slider="Salud vital",
            nombre_ui="Farmacias",
            peso=9.0,
            limite=2.0,
        )
    }


def test_recorta_conteos_al_limite_de_la_actividad():
    tabla = _tabla_conteos()

    saturada, _ = aplicar_saturacion(tabla, _configuraciones())

    assert saturada["sat_farmacia"].iloc[0] == 2.0


def test_conserva_conteos_por_debajo_del_limite():
    tabla = _tabla_conteos()

    saturada, _ = aplicar_saturacion(tabla, _configuraciones())

    assert saturada["sat_bar"].iloc[0] == 1.0


def test_actividad_sin_configuracion_pasa_sin_recortar():
    tabla = _tabla_conteos()

    saturada, sin_limite = aplicar_saturacion(tabla, _configuraciones())

    assert saturada["sat_bar"].iloc[0] == 1.0
    assert sin_limite == ["bar"]


def test_mantiene_las_columnas_originales():
    tabla = _tabla_conteos()

    saturada, _ = aplicar_saturacion(tabla, _configuraciones())

    assert "q_farmacia" in saturada.columns
    assert "geometry" in saturada.columns
