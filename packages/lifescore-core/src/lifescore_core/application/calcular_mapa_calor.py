from collections.abc import Mapping

import numpy as np

from lifescore_core.domain.models.actividad_config import ActividadConfig
from lifescore_core.domain.models.preferencias_usuario import PreferenciasUsuario
from lifescore_core.domain.models.resultados import PuntuacionHexagono
from lifescore_core.domain.scoring.agregacion import puntuacion_final, puntuaciones_por_grupo
from lifescore_core.domain.scoring.paleta_colores import color_para_puntuacion
from lifescore_core.ports.repositorio_hexagonos import RepositorioHexagonos


def calcular_mapa_calor(
    repositorio: RepositorioHexagonos,
    configuraciones: Mapping[str, ActividadConfig],
    preferencias: PreferenciasUsuario,
) -> list[PuntuacionHexagono]:
    tabla = repositorio.obtener_columnas_hexagonos()
    valores = {
        clave: tabla.valores_por_actividad[clave]
        for clave in configuraciones
        if clave in tabla.valores_por_actividad
    }
    puntuaciones_grupos = puntuaciones_por_grupo(valores, configuraciones, preferencias)
    puntuaciones = np.broadcast_to(
        np.asarray(puntuacion_final(puntuaciones_grupos, preferencias)),
        tabla.identificadores.shape,
    )
    return [
        PuntuacionHexagono(
            identificador=str(identificador),
            puntuacion=round(float(puntuacion), 2),
            color=color_para_puntuacion(round(float(puntuacion), 2)),
        )
        for identificador, puntuacion in zip(tabla.identificadores, puntuaciones, strict=True)
    ]
