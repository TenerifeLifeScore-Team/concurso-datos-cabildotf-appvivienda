from dashboard.adapters.presentation.vista_mapa_calor import convertir_color_a_rgb
from dashboard.logic.coordenadas import ordenar_conteo


def test_ordenar_conteo_redondea_y_ordena_de_mayor_a_menor():
    conteo = {"bar": 1.234, "farmacia": 5.678, "cafe": 2.0}

    ordenado = ordenar_conteo(conteo)

    assert list(ordenado.items()) == [
        ("farmacia", 5.68),
        ("cafe", 2.0),
        ("bar", 1.23),
    ]


def test_ordenar_conteo_descarta_valores_cero():
    ordenado = ordenar_conteo({"bar": 0.0, "farmacia": 1.0})

    assert ordenado == {"farmacia": 1.0}


def test_convertir_color_a_rgb_descompone_el_codigo_hex():
    assert convertir_color_a_rgb("#bad51a") == [186, 213, 26]


def test_convertir_color_a_rgb_con_canales_de_un_digito():
    assert convertir_color_a_rgb("#006eff") == [0, 110, 255]
