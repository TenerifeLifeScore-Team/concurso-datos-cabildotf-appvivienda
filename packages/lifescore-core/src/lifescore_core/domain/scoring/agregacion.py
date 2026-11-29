from collections.abc import Mapping

import numpy as np
from numpy.typing import NDArray

from lifescore_core.domain.constantes import (
    ESCALA_PUNTUACION,
    PUNTUACION_MAXIMA,
    PUNTUACION_MINIMA,
)
from lifescore_core.domain.models.actividad_config import ActividadConfig
from lifescore_core.domain.models.preferencias_usuario import PreferenciasUsuario

ValorActividad = float | NDArray[np.floating]
PuntuacionGrupo = float | NDArray[np.floating]


def saturar(valor: ValorActividad, limite: float) -> ValorActividad:
    return np.minimum(valor, limite)


def puntuaciones_por_grupo(
    valores_por_actividad: Mapping[str, ValorActividad],
    configuraciones: Mapping[str, ActividadConfig],
    preferencias: PreferenciasUsuario,
) -> dict[str, PuntuacionGrupo]:
    numeradores: dict[str, ValorActividad] = {}
    denominadores: dict[str, float] = {}
    for clave, config in configuraciones.items():
        if not preferencias.actividad_activada(clave):
            continue
        valor = valores_por_actividad.get(clave)
        if valor is None:
            continue
        grupo = config.grupo_slider
        numeradores[grupo] = numeradores.get(grupo, 0.0) + valor * config.peso
        denominadores[grupo] = denominadores.get(grupo, 0.0) + config.limite * config.peso
    return {
        grupo: _normalizar(numerador, denominadores[grupo])
        for grupo, numerador in numeradores.items()
    }


def puntuacion_final(
    puntuaciones_grupos: Mapping[str, PuntuacionGrupo],
    preferencias: PreferenciasUsuario,
) -> PuntuacionGrupo:
    numerador: PuntuacionGrupo = 0.0
    denominador = 0.0
    for grupo, puntuacion in puntuaciones_grupos.items():
        peso = preferencias.peso_grupo(grupo)
        numerador = numerador + puntuacion * peso
        denominador += peso
    if denominador <= 0:
        return _ceros_similar(numerador)
    return np.clip(numerador / denominador, PUNTUACION_MINIMA, PUNTUACION_MAXIMA)


def _normalizar(numerador: ValorActividad, denominador: float) -> PuntuacionGrupo:
    if denominador <= 0:
        return _ceros_similar(numerador)
    puntuacion = (numerador / denominador) * ESCALA_PUNTUACION
    return np.clip(puntuacion, PUNTUACION_MINIMA, PUNTUACION_MAXIMA)


def _ceros_similar(valor: PuntuacionGrupo) -> PuntuacionGrupo:
    if isinstance(valor, np.ndarray):
        return np.zeros_like(valor)
    return 0.0
