import json
from pathlib import Path
from typing import Any

from lifescore_core.domain.models.actividad_config import ActividadConfig


def cargar_configuracion(ruta: Path) -> dict[str, ActividadConfig]:
    with ruta.open(encoding="utf-8") as archivo:
        datos: dict[str, dict[str, Any]] = json.load(archivo)
    return {
        clave: ActividadConfig.desde_diccionario(clave, valores) for clave, valores in datos.items()
    }
