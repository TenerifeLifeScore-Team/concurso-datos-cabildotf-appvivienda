from lifescore_core.application.obtener_configuracion_ui import construir_configuracion_ui
from lifescore_core.domain.models.actividad_config import ActividadConfig


def _crear_actividad(
    clave: str,
    macro: str,
    grupo: str,
    nombre_ui: str,
) -> ActividadConfig:
    return ActividadConfig(
        clave=clave,
        macro_categoria=macro,
        grupo_slider=grupo,
        nombre_ui=nombre_ui,
        peso=1.0,
        limite=1.0,
    )


def test_agrupa_actividades_por_macro_grupo_y_nombre_ui():
    configuraciones = {
        "farmacia": _crear_actividad("farmacia", "Salud", "Salud vital", "Farmacias"),
        "centro de salud": _crear_actividad(
            "centro de salud", "Salud", "Salud vital", "Centros de salud"
        ),
    }

    ui = construir_configuracion_ui(configuraciones)

    assert ui == {
        "Salud": {
            "Salud vital": [
                {"label": "Centros de salud", "ids": ["centro de salud"]},
                {"label": "Farmacias", "ids": ["farmacia"]},
            ]
        }
    }


def test_actividades_con_mismo_nombre_ui_comparten_item():
    configuraciones = {
        "guagua": _crear_actividad("guagua", "Movilidad", "Transporte", "Paradas"),
        "tranvia": _crear_actividad("tranvia", "Movilidad", "Transporte", "Paradas"),
    }

    ui = construir_configuracion_ui(configuraciones)

    assert ui["Movilidad"]["Transporte"] == [{"label": "Paradas", "ids": ["guagua", "tranvia"]}]


def test_orden_alfabetico_por_nombre_ui():
    configuraciones = {
        "zeta": _crear_actividad("zeta", "M", "G", "Zeta"),
        "alfa": _crear_actividad("alfa", "M", "G", "Alfa"),
    }

    ui = construir_configuracion_ui(configuraciones)

    etiquetas = [item["label"] for item in ui["M"]["G"]]
    assert etiquetas == ["Alfa", "Zeta"]
