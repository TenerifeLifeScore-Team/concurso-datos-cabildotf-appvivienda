import numpy as np

from lifescore_core.application.analizar_punto import analizar_punto
from lifescore_core.domain.models.actividad_config import ActividadConfig
from lifescore_core.domain.models.preferencias_usuario import PreferenciasUsuario
from lifescore_core.domain.models.puntos_proyectados import PuntosProyectados


class RepositorioPuntosInteresFalso:
    def __init__(self, coordenadas: list[tuple[float, float]], actividades: list[str]) -> None:
        self._puntos = PuntosProyectados(
            coordenadas_metros=np.array(coordenadas),
            actividades=np.array(actividades),
        )

    def obtener_puntos_proyectados(self) -> PuntosProyectados:
        return self._puntos

    def proyectar_punto(self, latitud: float, longitud: float) -> np.ndarray:
        return np.array([0.0, 0.0])


def _crear_actividad(clave: str, limite: float = 10.0) -> ActividadConfig:
    return ActividadConfig(
        clave=clave,
        macro_categoria="Macro",
        grupo_slider="Grupo",
        nombre_ui=clave,
        peso=1.0,
        limite=limite,
    )


def test_conteo_efectivo_suma_factores_por_actividad():
    repositorio = RepositorioPuntosInteresFalso(
        [(100.0, 0.0), (300.0, 0.0), (600.0, 0.0), (6000.0, 0.0)],
        ["farmacia", "farmacia", "bar", "bar"],
    )
    configuraciones = {
        "farmacia": _crear_actividad("farmacia"),
        "bar": _crear_actividad("bar"),
    }

    resultado = analizar_punto(0.0, 0.0, repositorio, configuraciones, PreferenciasUsuario())

    assert resultado.conteo_efectivo["farmacia"] == 2.0
    assert resultado.conteo_efectivo["bar"] == 0.5


def test_puntuacion_se_recorta_con_el_limite_de_la_actividad():
    repositorio = RepositorioPuntosInteresFalso(
        [(100.0, 0.0), (300.0, 0.0)],
        ["farmacia", "farmacia"],
    )
    configuraciones = {"farmacia": _crear_actividad("farmacia", limite=1.0)}

    resultado = analizar_punto(0.0, 0.0, repositorio, configuraciones, PreferenciasUsuario())

    assert resultado.puntuacion == 10.0


def test_actividades_sin_puntos_cuentan_cero_en_el_denominador():
    repositorio = RepositorioPuntosInteresFalso([(100.0, 0.0)], ["farmacia"])
    configuraciones = {
        "farmacia": _crear_actividad("farmacia", limite=1.0),
        "veterinaria": _crear_actividad("veterinaria", limite=1.0),
    }

    resultado = analizar_punto(0.0, 0.0, repositorio, configuraciones, PreferenciasUsuario())

    assert resultado.puntuacion == 5.0


def test_conteo_filtrado_excluye_actividades_desmarcadas_y_no_configuradas():
    repositorio = RepositorioPuntosInteresFalso(
        [(100.0, 0.0), (200.0, 0.0)],
        ["farmacia", "chiringuito"],
    )
    configuraciones = {
        "farmacia": _crear_actividad("farmacia"),
        "bar": _crear_actividad("bar"),
    }
    preferencias = PreferenciasUsuario(checks={"farmacia": False})

    resultado = analizar_punto(0.0, 0.0, repositorio, configuraciones, preferencias)

    assert "farmacia" not in resultado.conteo_efectivo
    assert "chiringuito" not in resultado.conteo_efectivo


def test_puntuacion_es_cero_cuando_no_hay_nada_cerca():
    repositorio = RepositorioPuntosInteresFalso([(9000.0, 0.0)], ["farmacia"])
    configuraciones = {"farmacia": _crear_actividad("farmacia")}

    resultado = analizar_punto(0.0, 0.0, repositorio, configuraciones, PreferenciasUsuario())

    assert resultado.puntuacion == 0.0
    assert resultado.conteo_efectivo == {}
