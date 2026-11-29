from types import SimpleNamespace

from backend.app.adapters.ai.generador_resumen_groq import GeneradorResumenGroq
from lifescore_core.ports.proveedor_resumen_ia import SolicitudResumen


class ClienteGroqFalso:
    def __init__(self) -> None:
        self.peticiones: list[dict] = []
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._crear_respuesta))

    def _crear_respuesta(self, **kwargs):
        self.peticiones.append(kwargs)
        return SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content="  Zona con encanto.  "))]
        )


def _solicitud() -> SolicitudResumen:
    return SolicitudResumen(
        contexto="- farmacia: presencia muy alta (1.20)",
        puntuacion=2.08,
        instruccion_tono="TONO DE EJEMPLO",
    )


def test_envia_modelo_temperatura_y_separador_al_proveedor():
    cliente = ClienteGroqFalso()
    generador = GeneradorResumenGroq(clave_api=None, modelo="modelo/personalizado", cliente=cliente)

    texto = generador.generar_resumen(_solicitud())

    peticion = cliente.peticiones[0]
    assert peticion["model"] == "modelo/personalizado"
    assert peticion["temperature"] == 0.7
    assert peticion["stop"] == ["\n\n"]
    assert texto == "Zona con encanto."


def test_los_mensajes_incluyen_contexto_tono_y_puntuacion():
    cliente = ClienteGroqFalso()
    generador = GeneradorResumenGroq(clave_api=None, modelo="modelo", cliente=cliente)

    generador.generar_resumen(_solicitud())

    sistema, usuario = cliente.peticiones[0]["messages"]
    assert sistema["role"] == "system"
    assert usuario["role"] == "user"
    assert "asesor inmobiliario experto en Tenerife" in sistema["content"]
    assert "2.08/10" in usuario["content"]
    assert "presencia muy alta" in usuario["content"]
    assert "TONO DE EJEMPLO" in usuario["content"]
