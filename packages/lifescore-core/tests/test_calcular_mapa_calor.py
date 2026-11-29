import numpy as np

from lifescore_core.application.calcular_mapa_calor import calcular_mapa_calor
from lifescore_core.domain.models.actividad_config import ActividadConfig
from lifescore_core.domain.models.preferencias_usuario import PreferenciasUsuario
from lifescore_core.domain.models.tabla_hexagonos import TablaHexagonos


class RepositorioHexagonosFalso:
    def __init__(self, identificadores: list[str], valores: dict[str, np.ndarray]) -> None:
        self._tabla = TablaHexagonos(
            identificadores=np.array(identificadores),
            valores_por_actividad=valores,
        )

    def obtener_columnas_hexagonos(self) -> TablaHexagonos:
        return self._tabla


def _crear_actividad(clave: str, limite: float = 1.0) -> ActividadConfig:
    return ActividadConfig(
        clave=clave,
        macro_categoria="Macro",
        grupo_slider="Grupo",
        nombre_ui=clave,
        peso=1.0,
        limite=limite,
    )


def test_devuelve_una_puntuacion_con_color_por_hexagono():
    repositorio = RepositorioHexagonosFalso(["h1"], {"farmacia": np.array([1.0])})
    configuraciones = {"farmacia": _crear_actividad("farmacia")}

    resultado = calcular_mapa_calor(repositorio, configuraciones, PreferenciasUsuario())

    assert resultado[0].identificador == "h1"
    assert resultado[0].puntuacion == 10.0
    assert resultado[0].color == "#006eff"


def test_actividad_sin_columna_en_la_tabla_se_ignora():
    repositorio = RepositorioHexagonosFalso(["h1"], {"farmacia": np.array([1.0])})
    configuraciones = {
        "farmacia": _crear_actividad("farmacia"),
        "veterinaria": _crear_actividad("veterinaria"),
    }

    resultado = calcular_mapa_calor(repositorio, configuraciones, PreferenciasUsuario())

    assert resultado[0].puntuacion == 10.0


def test_todas_las_actividades_desmarcadas_devuelven_ceros():
    repositorio = RepositorioHexagonosFalso(["h1"], {"farmacia": np.array([1.0])})
    configuraciones = {"farmacia": _crear_actividad("farmacia")}
    preferencias = PreferenciasUsuario(checks={"farmacia": False})

    resultado = calcular_mapa_calor(repositorio, configuraciones, preferencias)

    assert resultado[0].puntuacion == 0.0
    assert resultado[0].color == "#ff3c3c"


def test_identificadores_se_convierten_a_texto():
    repositorio = RepositorioHexagonosFalso([123], {"farmacia": np.array([1.0])})
    configuraciones = {"farmacia": _crear_actividad("farmacia")}

    resultado = calcular_mapa_calor(repositorio, configuraciones, PreferenciasUsuario())

    assert isinstance(resultado[0].identificador, str)


def test_sin_configuracion_todos_los_hexagonos_son_cero():
    repositorio = RepositorioHexagonosFalso(["h1", "h2"], {"farmacia": np.array([1.0, 1.0])})

    resultado = calcular_mapa_calor(repositorio, {}, PreferenciasUsuario())

    assert [hexagono.puntuacion for hexagono in resultado] == [0.0, 0.0]
