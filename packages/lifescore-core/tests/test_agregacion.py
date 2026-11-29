import numpy as np

from lifescore_core.domain.models.actividad_config import ActividadConfig
from lifescore_core.domain.models.preferencias_usuario import PreferenciasUsuario
from lifescore_core.domain.scoring.agregacion import (
    puntuacion_final,
    puntuaciones_por_grupo,
    saturar,
)


def _crear_actividad(
    clave: str,
    grupo: str = "Servicios",
    peso: float = 1.0,
    limite: float = 1.0,
) -> ActividadConfig:
    return ActividadConfig(
        clave=clave,
        macro_categoria="Macro",
        grupo_slider=grupo,
        nombre_ui=clave,
        peso=peso,
        limite=limite,
    )


def test_puntuacion_grupo_es_proporcional_a_valores_saturados():
    configuraciones = {"centro de salud": _crear_actividad("centro de salud", peso=2, limite=4)}
    valores = {"centro de salud": 2.0}

    grupos = puntuaciones_por_grupo(valores, configuraciones, PreferenciasUsuario())

    assert grupos["Servicios"] == 5.0


def test_actividad_desmarcada_no_altera_numerador_ni_denominador():
    configuraciones = {
        "farmacia": _crear_actividad("farmacia", peso=1, limite=1),
        "veterinaria": _crear_actividad("veterinaria", peso=1, limite=1),
    }
    valores = {"farmacia": 1.0, "veterinaria": 0.0}

    con_ambas = puntuaciones_por_grupo(
        valores, configuraciones, PreferenciasUsuario(checks={"veterinaria": False})
    )

    assert con_ambas["Servicios"] == 10.0


def test_actividad_sin_valor_no_se_tiene_en_cuenta():
    configuraciones = {
        "farmacia": _crear_actividad("farmacia", peso=1, limite=1),
        "veterinaria": _crear_actividad("veterinaria", peso=1, limite=1),
    }
    valores = {"farmacia": 1.0}

    grupos = puntuaciones_por_grupo(valores, configuraciones, PreferenciasUsuario())

    assert grupos["Servicios"] == 10.0


def test_puntuacion_grupo_se_recorta_a_la_escala():
    configuraciones = {"comercio": _crear_actividad("comercio", peso=1, limite=1)}
    valores = {"comercio": 5.0}

    grupos = puntuaciones_por_grupo(valores, configuraciones, PreferenciasUsuario())

    assert grupos["Servicios"] == 10.0


def test_puntuacion_grupo_con_peso_cero_es_cero():
    configuraciones = {"comercio": _crear_actividad("comercio", peso=0, limite=3)}
    valores = {"comercio": 1.0}

    grupos = puntuaciones_por_grupo(valores, configuraciones, PreferenciasUsuario())

    assert grupos["Servicios"] == 0.0


def test_puntuaciones_por_grupo_con_arreglos_calcula_por_fila():
    configuraciones = {"farmacia": _crear_actividad("farmacia", peso=1, limite=1)}
    valores = {"farmacia": np.array([0.0, 1.0])}

    grupos = puntuaciones_por_grupo(valores, configuraciones, PreferenciasUsuario())

    assert np.allclose(grupos["Servicios"], [0.0, 10.0])


def test_puntuacion_final_es_media_ponderada_por_sliders():
    configuraciones = {
        "salud": _crear_actividad("salud", grupo="Salud", peso=1, limite=1),
        "ocio": _crear_actividad("ocio", grupo="Ocio", peso=1, limite=1),
    }
    valores = {"salud": 1.0, "ocio": 0.0}
    preferencias = PreferenciasUsuario(sliders={"Salud": 5.0, "Ocio": 1.0})

    grupos = puntuaciones_por_grupo(valores, configuraciones, preferencias)
    final = puntuacion_final(grupos, preferencias)

    assert final == 8.333333333333334


def test_puntuacion_final_usa_slider_por_defecto_cuando_falta():
    configuraciones = {"salud": _crear_actividad("salud", grupo="Salud", peso=1, limite=1)}
    valores = {"salud": 1.0}
    grupos = puntuaciones_por_grupo(valores, configuraciones, PreferenciasUsuario())

    final = puntuacion_final(grupos, PreferenciasUsuario())

    assert final == 10.0


def test_puntuacion_final_con_sliders_en_cero_es_cero():
    configuraciones = {"salud": _crear_actividad("salud", grupo="Salud", peso=1, limite=1)}
    valores = {"salud": 1.0}
    grupos = puntuaciones_por_grupo(valores, configuraciones, PreferenciasUsuario())
    preferencias = PreferenciasUsuario(sliders={"Salud": 0.0})

    final = puntuacion_final(grupos, preferencias)

    assert final == 0.0


def test_puntuacion_final_sin_grupos_es_cero():
    final = puntuacion_final({}, PreferenciasUsuario())

    assert final == 0.0


def test_puntuacion_final_con_arreglos_y_sliders_en_cero_devuelve_ceros():
    grupos = {"Salud": np.array([10.0, 5.0])}
    preferencias = PreferenciasUsuario(sliders={"Salud": 0.0})

    final = puntuacion_final(grupos, preferencias)

    assert np.allclose(final, [0.0, 0.0])


def test_saturar_limita_valor_al_tope():
    assert saturar(5.0, 2.0) == 2.0


def test_saturar_conserva_valor_dentro_del_tope():
    assert saturar(1.0, 2.0) == 1.0
