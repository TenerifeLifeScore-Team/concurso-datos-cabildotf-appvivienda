import pytest

from lifescore_core.application.redactar_resumen_zona import (
    MENSAJE_RESPALDO,
    MENSAJE_SIN_DATOS,
    TONO_ACEPTABLE,
    TONO_BAJA,
    TONO_EXCELENTE,
    TONO_MEDIA,
    TONO_MUY_ACEPTABLE,
    construir_contexto,
    instruccion_tono,
    redactar_resumen_zona,
)
from lifescore_core.domain.models.preferencias_usuario import PreferenciasUsuario
from lifescore_core.domain.models.resultados import ResultadoPunto
from lifescore_core.ports.proveedor_resumen_ia import SolicitudResumen


class ProveedorResumenIAFalso:
    def __init__(self, respuesta: str = " resumen ") -> None:
        self.respuesta = respuesta
        self.solicitudes: list[SolicitudResumen] = []

    def generar_resumen(self, solicitud: SolicitudResumen) -> str:
        self.solicitudes.append(solicitud)
        return self.respuesta


class ProveedorResumenIAConFallo:
    def generar_resumen(self, solicitud: SolicitudResumen) -> str:
        raise RuntimeError("sin conexión")


def test_puntuacion_cero_devuelve_mensaje_sin_datos_sin_llamar_al_proveedor():
    proveedor = ProveedorResumenIAFalso()
    resultado = ResultadoPunto(puntuacion=0.0, conteo_efectivo={})

    texto = redactar_resumen_zona(resultado, PreferenciasUsuario(), proveedor)

    assert texto == MENSAJE_SIN_DATOS
    assert proveedor.solicitudes == []


def test_devuelve_la_respuesta_del_proveedor_sin_espacios():
    proveedor = ProveedorResumenIAFalso(respuesta="  muy buena zona  ")
    resultado = ResultadoPunto(puntuacion=6.0, conteo_efectivo={"farmacia": 1.0})

    texto = redactar_resumen_zona(resultado, PreferenciasUsuario(), proveedor)

    assert texto == "muy buena zona"


def test_fallo_del_proveedor_devuelve_mensaje_de_respaldo():
    resultado = ResultadoPunto(puntuacion=6.0, conteo_efectivo={"farmacia": 1.0})

    texto = redactar_resumen_zona(resultado, PreferenciasUsuario(), ProveedorResumenIAConFallo())

    assert texto == MENSAJE_RESPALDO


@pytest.mark.parametrize(
    ("puntuacion", "tono_esperado"),
    [
        (0.1, TONO_BAJA),
        (1.5, TONO_BAJA),
        (1.6, TONO_MEDIA),
        (4.0, TONO_MEDIA),
        (4.1, TONO_ACEPTABLE),
        (7.0, TONO_ACEPTABLE),
        (7.1, TONO_EXCELENTE),
        (8.5, TONO_MUY_ACEPTABLE),
        (9.9, TONO_MUY_ACEPTABLE),
    ],
)
def test_tono_se_ajusta_a_la_puntuacion(puntuacion, tono_esperado):
    assert instruccion_tono(puntuacion) == tono_esperado


def test_contexto_filtra_ruido_y_clasifica_intensidad():
    conteo = {"bar": 0.05, "cafe": 0.5, "farmacia": 1.0, "restaurante": 3.0}

    contexto = construir_contexto(conteo, {})

    assert "bar" not in contexto
    assert "cafe: presencia baja" in contexto
    assert "farmacia: presencia media" in contexto
    assert "restaurante: presencia muy alta" in contexto


def test_contexto_marca_intereses_altos_y_bajos():
    sliders = {"Ocio": 5.0, "Salud": 0.0, "Transporte": 3.0}

    contexto = construir_contexto({}, sliders)

    assert "Ocio (Prioridad ALTA)" in contexto
    assert "Salud (No le interesa)" in contexto
    assert "Transporte" not in contexto


def test_contexto_sin_datos_relevantes_usa_mensajes_por_defecto():
    contexto = construir_contexto({}, {})

    assert "No se detectan servicios relevantes cerca." in contexto
    assert "Perfil de usuario balanceado (sin preferencias extremas)." in contexto
