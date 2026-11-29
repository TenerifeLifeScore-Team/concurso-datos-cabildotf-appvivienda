import json
import logging
import shutil
from collections.abc import Iterable
from pathlib import Path

import geopandas as gpd

from etl.adapters.geojson import EscritorGeoJSONFichero, LectorGeoJSONFichero
from etl.adapters.reglas_excel import LectorReglasExcel
from etl.config import (
    FICHERO_CONFIGURACION,
    FICHERO_GRID,
    FICHERO_PUNTOS_INTERES,
    FICHERO_TABLA_MAESTRA,
    FICHERO_TABLA_SATURADA,
    FICHERO_TABLA_SATURADA_SUAVIZADA,
    RutasPipeline,
)
from etl.domain.construccion_grid import construir_grid_hexagonal
from etl.domain.conteo_hexagonos import contar_puntos_por_hexagono
from etl.domain.diccionario_actividades import construir_diccionario_actividades
from etl.domain.saturacion import aplicar_saturacion
from etl.domain.suavizado_espacial import aplicar_suavizado
from etl.domain.unificacion_puntos import COLUMNA_TIPO, unificar_puntos
from etl.ports.lectura import LectorGeoJSON
from lifescore_core.domain.models.actividad_config import serializar_configuracion

logger = logging.getLogger(__name__)


def ejecutar_pipeline(rutas: RutasPipeline | None = None) -> None:
    rutas = rutas or RutasPipeline.predeterminadas()
    lector = LectorGeoJSONFichero()
    escritor = EscritorGeoJSONFichero()

    rutas.directorio_procesado.mkdir(parents=True, exist_ok=True)
    logger.info("=== INICIANDO PIPELINE DE DATOS LIFESCORE ===")

    logger.info("FASE 0: creando tablero hexagonal")
    municipios = lector.leer(rutas.ruta_municipios)
    grid = construir_grid_hexagonal(municipios)
    escritor.escribir(grid, rutas.directorio_procesado / FICHERO_GRID)

    logger.info("FASE 1: construyendo diccionario de actividades")
    hojas = LectorReglasExcel().leer_hojas(rutas.ruta_reglas)
    configuraciones = construir_diccionario_actividades(hojas)
    with (rutas.directorio_procesado / FICHERO_CONFIGURACION).open(
        "w", encoding="utf-8"
    ) as archivo:
        json.dump(
            serializar_configuracion(configuraciones),
            archivo,
            ensure_ascii=False,
            indent=4,
        )

    logger.info("FASE 1.5: generando mega-tabla de puntos")
    capas = _leer_capas_limpias(rutas.directorio_limpio, lector)
    puntos = unificar_puntos(capas)
    escritor.escribir(puntos, rutas.directorio_procesado / FICHERO_PUNTOS_INTERES)

    logger.info("FASE 2: creando tabla maestra")
    tabla_maestra = contar_puntos_por_hexagono(grid, capas)
    escritor.escribir(tabla_maestra, rutas.directorio_procesado / FICHERO_TABLA_MAESTRA)

    logger.info("FASE 3: aplicando límites de saturación")
    tabla_saturada, sin_limite = aplicar_saturacion(tabla_maestra, configuraciones)
    for actividad in sin_limite:
        logger.warning("Actividad en el mapa pero sin límite en el Excel: %s", actividad)
    escritor.escribir(tabla_saturada, rutas.directorio_procesado / FICHERO_TABLA_SATURADA)

    logger.info("FASE 4: aplicando suavizado espacial")
    suavizada = aplicar_suavizado(tabla_saturada)
    escritor.escribir(suavizada, rutas.directorio_procesado / FICHERO_TABLA_SATURADA_SUAVIZADA)

    for nombre_fichero, destinos in rutas.destinos_por_fichero.items():
        _replicar(rutas.directorio_procesado / nombre_fichero, destinos)

    logger.info("=== PIPELINE COMPLETADO ===")


def _leer_capas_limpias(
    directorio: Path,
    lector: LectorGeoJSON,
) -> list[gpd.GeoDataFrame]:
    capas = []
    for ruta in sorted(directorio.glob("*.geojson")):
        capa = lector.leer(ruta)
        if COLUMNA_TIPO not in capa.columns:
            logger.warning("Capa sin columna '%s' omitida: %s", COLUMNA_TIPO, ruta.name)
            continue
        capas.append(capa)
    return capas


def _replicar(origen: Path, destinos: Iterable[Path]) -> None:
    for destino in destinos:
        if destino.resolve() == origen.parent.resolve():
            continue
        destino.mkdir(parents=True, exist_ok=True)
        ruta_copia = destino / origen.name
        shutil.copy2(origen, ruta_copia)
        logger.info("Replicado en: %s", ruta_copia)
