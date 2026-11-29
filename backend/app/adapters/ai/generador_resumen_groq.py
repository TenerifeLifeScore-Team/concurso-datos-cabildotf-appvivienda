from groq import Groq

from lifescore_core.ports.proveedor_resumen_ia import ProveedorResumenIA, SolicitudResumen

TEMPERATURA_RESUMEN = 0.7
SEPARADOR_PARRAFOS = "\n\n"

MENSAJE_SISTEMA = """
Eres un asesor inmobiliario experto en Tenerife.
Esta es una app para el Cabildo de Tenerife, por lo que siempre debes ser algo optimista,
pero también realista.
Tu objetivo es escribir un micro-resumen (2 frases muy cortas) justificando la puntuación
de una zona.
Céntrate en la relación entre lo que el usuario pide y lo que hay (o lo que falta)
A GRANDES RASGOS.
No menciones la nota numérica en el texto, solo explica el porqué.
Usa un tono cercano y que sea fácil de entender para el usuario, dirigiéndote en segunda
persona tuteando al usuario que busca información en esa zona.
Solo debes devolver las dos frases del resumen, nada de introducciones ni saludos.
Es muy importante que te centres en el perfil del usuario y que lo compares con las cosas
que hay, y explicando la puntuación obtenida.
"""


class GeneradorResumenGroq(ProveedorResumenIA):
    def __init__(
        self,
        clave_api: str | None,
        modelo: str,
        temperatura: float = TEMPERATURA_RESUMEN,
        cliente: Groq | None = None,
    ) -> None:
        self._clave_api = clave_api
        self._modelo = modelo
        self._temperatura = temperatura
        self._cliente = cliente

    def generar_resumen(self, solicitud: SolicitudResumen) -> str:
        respuesta = self._obtener_cliente().chat.completions.create(
            messages=[
                {"role": "system", "content": MENSAJE_SISTEMA.strip()},
                {"role": "user", "content": _mensaje_usuario(solicitud)},
            ],
            model=self._modelo,
            temperature=self._temperatura,
            stop=[SEPARADOR_PARRAFOS],
        )
        return respuesta.choices[0].message.content.strip()

    def _obtener_cliente(self) -> Groq:
        if self._cliente is None:
            self._cliente = Groq(api_key=self._clave_api)
        return self._cliente


def _mensaje_usuario(solicitud: SolicitudResumen) -> str:
    return f"""
    DATOS TÉCNICOS:
    - Puntuación de compatibilidad calculada: {solicitud.puntuacion}/10.
    - Perfil y Entorno:
    {solicitud.contexto}

    INSTRUCCIONES DE TONO:
    {solicitud.instruccion_tono}

    Por favor, genera el micro-resumen ahora:
    """.strip()
