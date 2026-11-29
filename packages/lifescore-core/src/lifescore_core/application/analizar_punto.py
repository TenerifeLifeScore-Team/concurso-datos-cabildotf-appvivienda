from collections.abc import Mapping

import numpy as np

from lifescore_core.domain.constantes import PUNTUACION_MAXIMA, PUNTUACION_MINIMA
from lifescore_core.domain.models.actividad_config import ActividadConfig
from lifescore_core.domain.models.preferencias_usuario import PreferenciasUsuario
from lifescore_core.domain.models.puntos_proyectados import PuntosProyectados
from lifescore_core.domain.models.resultados import ResultadoPunto
from lifescore_core.domain.scoring.agregacion import (
    puntuacion_final,
    puntuaciones_por_grupo,
    saturar,
)
from lifescore_core.domain.scoring.proximidad import factores_proximidad
from lifescore_core.ports.repositorio_puntos_interes import RepositorioPuntosInteres


def analizar_punto(
    latitud: float,
    longitud: float,
    repositorio: RepositorioPuntosInteres,
    configuraciones: Mapping[str, ActividadConfig],
    preferencias: PreferenciasUsuario,
) -> ResultadoPunto:
    puntos = repositorio.obtener_puntos_proyectados()
    punto = repositorio.proyectar_punto(latitud, longitud)
    conteo_efectivo = _calcular_conteo_efectivo(puntos, punto)
    valores = {
        clave: saturar(conteo_efectivo.get(clave, 0.0), config.limite)
        for clave, config in configuraciones.items()
    }
    puntuaciones_grupos = puntuaciones_por_grupo(valores, configuraciones, preferencias)
    puntuacion = float(
        np.clip(
            puntuacion_final(puntuaciones_grupos, preferencias),
            PUNTUACION_MINIMA,
            PUNTUACION_MAXIMA,
        )
    )
    conteo_filtrado = {
        clave: valor
        for clave, valor in conteo_efectivo.items()
        if clave in configuraciones and preferencias.actividad_activada(clave)
    }
    return ResultadoPunto(puntuacion=round(puntuacion, 2), conteo_efectivo=conteo_filtrado)


def _calcular_conteo_efectivo(
    puntos: PuntosProyectados,
    punto: np.ndarray,
) -> dict[str, float]:
    distancias = np.linalg.norm(puntos.coordenadas_metros - punto, axis=1)
    factores = factores_proximidad(distancias)
    utiles = factores > 0
    claves, indices = np.unique(puntos.actividades[utiles], return_inverse=True)
    sumas = np.bincount(indices, weights=factores[utiles])
    return {str(clave): float(suma) for clave, suma in zip(claves, sumas, strict=True)}
