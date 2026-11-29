from collections.abc import Mapping

from lifescore_core.domain.models.preferencias_usuario import PreferenciasUsuario
from lifescore_core.domain.models.resultados import ResultadoPunto
from lifescore_core.ports.proveedor_resumen_ia import ProveedorResumenIA, SolicitudResumen

MENSAJE_SIN_DATOS = "No hay datos suficientes en esta zona."
MENSAJE_RESPALDO = "Disfruta de esta zona explorando sus servicios cercanos."

UMBRAL_RUIDO_PRESENCIA = 0.1
UMBRAL_PRESENCIA_MEDIA = 0.8
UMBRAL_PRESENCIA_ALTA = 2.0
UMBRAL_INTERES_ALTO = 3.5
UMBRAL_INTERES_BAJO = 1.5
UMBRAL_PUNTUACION_BAJA = 1.5
UMBRAL_PUNTUACION_MEDIA = 4.0
UMBRAL_PUNTUACION_ACEPTABLE = 7.0
UMBRAL_PUNTUACION_MUY_ACEPTABLE = 8.5

TONO_BAJA = (
    "La puntuación es BAJA. Sé empático pero realista. "
    "Advierte educadamente de que esta zona no cumple sus expectativas principales."
)
TONO_MEDIA = (
    "La puntuación es MEDIA/ACEPTABLE. Sé equilibrado: destaca lo bueno pero "
    "menciona lo que falta sin ser dramático."
)
TONO_ACEPTABLE = (
    "La puntuación es ACEPTABLE. Sé equilibrado y algo optimista: destaca lo bueno "
    "pero menciona lo que falta sin ser dramático."
)
TONO_MUY_ACEPTABLE = (
    "La puntuación es MUY ACEPTABLE. Sé equilibrado y optimista: destaca lo bueno "
    "y menciona algo que puede faltar pero que es mínimo."
)
TONO_EXCELENTE = "La puntuación es EXCELENTE. Sé positivo y habla bien de la ubicación."


def redactar_resumen_zona(
    resultado: ResultadoPunto,
    preferencias: PreferenciasUsuario,
    proveedor: ProveedorResumenIA,
) -> str:
    if resultado.puntuacion == 0:
        return MENSAJE_SIN_DATOS
    solicitud = SolicitudResumen(
        contexto=construir_contexto(resultado.conteo_efectivo, preferencias.sliders),
        puntuacion=resultado.puntuacion,
        instruccion_tono=instruccion_tono(resultado.puntuacion),
    )
    try:
        return proveedor.generar_resumen(solicitud).strip()
    except Exception:
        return MENSAJE_RESPALDO


def construir_contexto(
    conteo_efectivo: Mapping[str, float],
    sliders: Mapping[str, float],
) -> str:
    presentes = [
        f"- {nombre}: {describir_intensidad(intensidad)} ({intensidad:.2f})"
        for nombre, intensidad in conteo_efectivo.items()
        if intensidad > UMBRAL_RUIDO_PRESENCIA
    ]
    texto_zona = "\n".join(presentes) if presentes else "No se detectan servicios relevantes cerca."
    intereses = []
    for grupo, peso in sliders.items():
        if peso >= UMBRAL_INTERES_ALTO:
            intereses.append(f"- {grupo} (Prioridad ALTA)")
        elif peso <= UMBRAL_INTERES_BAJO:
            intereses.append(f"- {grupo} (No le interesa)")
    texto_usuario = (
        "\n".join(intereses)
        if intereses
        else "Perfil de usuario balanceado (sin preferencias extremas)."
    )
    return f"""
    CONTEXTO DE LA UBICACIÓN DETECTADA:
    {texto_zona}

    PREFERENCIAS DEL CIUDADANO:
    {texto_usuario}

    TAREA:
    Analiza si esta ubicación encaja con el ciudadano basándote en la correlación
    entre lo que hay y lo que busca.
    """


def describir_intensidad(intensidad: float) -> str:
    if intensidad > UMBRAL_PRESENCIA_ALTA:
        return "presencia muy alta"
    if intensidad > UMBRAL_PRESENCIA_MEDIA:
        return "presencia media"
    return "presencia baja"


def instruccion_tono(puntuacion: float) -> str:
    if puntuacion <= UMBRAL_PUNTUACION_BAJA:
        return TONO_BAJA
    if puntuacion <= UMBRAL_PUNTUACION_MEDIA:
        return TONO_MEDIA
    if puntuacion <= UMBRAL_PUNTUACION_ACEPTABLE:
        return TONO_ACEPTABLE
    if puntuacion >= UMBRAL_PUNTUACION_MUY_ACEPTABLE:
        return TONO_MUY_ACEPTABLE
    return TONO_EXCELENTE
