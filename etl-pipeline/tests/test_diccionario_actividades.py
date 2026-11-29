import pandas as pd
from etl.domain.diccionario_actividades import construir_diccionario_actividades


def _hoja(filas: list[list]) -> pd.DataFrame:
    columnas = ["grupo", "actividad", "peso", "limite", "nombre_web"]
    return pd.DataFrame(filas, columns=columnas)


def test_asigna_macro_categoria_segun_el_grupo():
    hoja = _hoja(
        [
            ["Ocio, Hobbies y Tecnología", "", "", "", ""],
            ["Ocio, Hobbies y Tecnología", "mascotas", 5, 2, "Mascotas"],
        ]
    )

    configuraciones = construir_diccionario_actividades({"Ocio": hoja})

    assert configuraciones["mascotas"].macro_categoria == "Ocio y estilo de vida"
    assert configuraciones["mascotas"].grupo_slider == "Ocio, Hobbies y Tecnología"


def test_grupo_se_rellena_desde_la_fila_anterior():
    hoja = _hoja(
        [
            ["Salud vital", "", "", "", ""],
            ["Salud vital", "farmacia", 9, 3, "Farmacias"],
            [None, "bar", 5, 2, "Bares"],
        ]
    )

    configuraciones = construir_diccionario_actividades({"Salud": hoja})

    assert configuraciones["bar"].grupo_slider == "Salud vital"
    assert configuraciones["bar"].macro_categoria == "Servicios básicos"


def test_nombre_ui_usa_el_nombre_web_cuando_existe():
    hoja = _hoja(
        [
            ["Salud vital", "", "", "", ""],
            ["Salud vital", "farmacia", 9, 3, "  Farmacias  "],
        ]
    )

    configuraciones = construir_diccionario_actividades({"Salud": hoja})

    assert configuraciones["farmacia"].nombre_ui == "Farmacias"


def test_nombre_ui_usa_la_actividad_cuando_la_celda_esta_vacia():
    hoja = _hoja(
        [
            ["Salud vital", "", "", "", ""],
            ["Salud vital", "farmacia", 9, 3, None],
        ]
    )

    configuraciones = construir_diccionario_actividades({"Salud": hoja})

    assert configuraciones["farmacia"].nombre_ui == "farmacia"


def test_convierte_peso_y_limite_a_decimal():
    hoja = _hoja(
        [
            ["Salud vital", "", "", "", ""],
            ["Salud vital", "farmacia", 9, 3, "Farmacias"],
        ]
    )

    configuraciones = construir_diccionario_actividades({"Salud": hoja})

    assert configuraciones["farmacia"].peso == 9.0
    assert configuraciones["farmacia"].limite == 3.0
