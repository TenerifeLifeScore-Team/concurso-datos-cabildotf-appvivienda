from lifescore_core.domain.models.actividad_config import (
    ActividadConfig,
    serializar_configuracion,
)

CONFIGURACION_COMPLETA = {
    "macro_categoria": "Servicios",
    "grupo_slider": "Salud vital",
    "peso": 9.0,
    "limite": 3.0,
    "nombre_ui": "Farmacias",
}


def test_desde_diccionario_construye_el_modelo():
    config = ActividadConfig.desde_diccionario("farmacia", CONFIGURACION_COMPLETA)

    assert config.clave == "farmacia"
    assert config.macro_categoria == "Servicios"
    assert config.grupo_slider == "Salud vital"
    assert config.peso == 9.0
    assert config.limite == 3.0
    assert config.nombre_ui == "Farmacias"


def test_desde_diccionario_usa_valores_por_defecto():
    config = ActividadConfig.desde_diccionario("comercio", {})

    assert config.macro_categoria == "Otros"
    assert config.grupo_slider == "Otros"
    assert config.nombre_ui == "comercio"
    assert config.peso == 1.0
    assert config.limite == 1.0


def test_serializacion_es_inversa_de_la_lectura():
    original = {"farmacia": CONFIGURACION_COMPLETA}
    configuraciones = {
        clave: ActividadConfig.desde_diccionario(clave, valores)
        for clave, valores in original.items()
    }

    assert serializar_configuracion(configuraciones) == original


def test_serializacion_mantiene_las_claves_de_la_actividad():
    configuraciones = {
        "farmacia": ActividadConfig.desde_diccionario("farmacia", CONFIGURACION_COMPLETA)
    }

    serializada = serializar_configuracion(configuraciones)

    assert list(serializada.keys()) == ["farmacia"]
    assert set(serializada["farmacia"].keys()) == {
        "macro_categoria",
        "grupo_slider",
        "peso",
        "limite",
        "nombre_ui",
    }
