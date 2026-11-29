import logging
from collections.abc import Mapping
from dataclasses import dataclass

from groq import Groq

from backend.app.adapters.ai.generador_resumen_groq import GeneradorResumenGroq
from backend.app.config import ConfiguracionAplicacion
from lifescore_core.adapters.geojson.configuracion import (
    cargar_configuracion as cargar_configuraciones_actividades,
)
from lifescore_core.adapters.geojson.hexagonos import RepositorioHexagonosGeoJSON
from lifescore_core.adapters.geojson.puntos_interes import RepositorioPuntosInteresGeoJSON
from lifescore_core.domain.models.actividad_config import ActividadConfig
from lifescore_core.ports.proveedor_resumen_ia import ProveedorResumenIA
from lifescore_core.ports.repositorio_hexagonos import RepositorioHexagonos
from lifescore_core.ports.repositorio_puntos_interes import RepositorioPuntosInteres

logger = logging.getLogger(__name__)

MENSAJE_FALTAN_DATOS = "Faltan datos de ejecución. Ejecuta `python scripts/descargar_datos.py`."


@dataclass(frozen=True)
class ContextoAplicacion:
    configuraciones: Mapping[str, ActividadConfig]
    repositorio_hexagonos: RepositorioHexagonos
    repositorio_puntos_interes: RepositorioPuntosInteres
    proveedor_resumen: ProveedorResumenIA


def construir_contexto(
    configuracion: ConfiguracionAplicacion,
    proveedor_resumen: ProveedorResumenIA | None = None,
) -> ContextoAplicacion:
    try:
        configuraciones = cargar_configuraciones_actividades(configuracion.ruta_configuracion)
        repositorio_hexagonos = RepositorioHexagonosGeoJSON(configuracion.ruta_hexagonos)
        repositorio_puntos = RepositorioPuntosInteresGeoJSON(configuracion.ruta_puntos_interes)
    except FileNotFoundError as error:
        raise RuntimeError(MENSAJE_FALTAN_DATOS) from error

    logger.info("Configuración cargada: %d actividades", len(configuraciones))
    logger.info(
        "Hexágonos cargados: %d",
        len(repositorio_hexagonos.obtener_columnas_hexagonos().identificadores),
    )
    logger.info(
        "Puntos de interés cargados: %d",
        len(repositorio_puntos.obtener_puntos_proyectados()),
    )

    proveedor = proveedor_resumen or _crear_proveedor_resumen(configuracion)
    return ContextoAplicacion(
        configuraciones=configuraciones,
        repositorio_hexagonos=repositorio_hexagonos,
        repositorio_puntos_interes=repositorio_puntos,
        proveedor_resumen=proveedor,
    )


def _crear_proveedor_resumen(
    configuracion: ConfiguracionAplicacion,
) -> GeneradorResumenGroq:
    return GeneradorResumenGroq(
        cliente=Groq(api_key=configuracion.clave_api_groq),
        modelo=configuracion.modelo_resumen,
    )
