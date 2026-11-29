from collections.abc import Mapping
from typing import Any

from lifescore_core.domain.models.actividad_config import ActividadConfig

ItemConfiguracionUI = dict[str, Any]


def construir_configuracion_ui(
    configuraciones: Mapping[str, ActividadConfig],
) -> dict[str, dict[str, list[ItemConfiguracionUI]]]:
    agrupadas: dict[str, dict[str, dict[str, list[str]]]] = {}
    for clave, config in configuraciones.items():
        grupos = agrupadas.setdefault(config.macro_categoria, {})
        nombres_ui = grupos.setdefault(config.grupo_slider, {})
        nombres_ui.setdefault(config.nombre_ui, []).append(clave)
    return {
        macro: {
            grupo: [
                {"label": nombre_ui, "ids": ids} for nombre_ui, ids in sorted(nombres_ui.items())
            ]
            for grupo, nombres_ui in grupos.items()
        }
        for macro, grupos in agrupadas.items()
    }
