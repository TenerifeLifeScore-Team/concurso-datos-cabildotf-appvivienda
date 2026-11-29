from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

RAIZ_ETL = Path(__file__).resolve().parents[1]
RAIZ_REPOSITORIO = RAIZ_ETL.parent

DIRECTORIO_RAW = RAIZ_ETL / "data-raw"
DIRECTORIO_LIMPIO = RAIZ_ETL / "data-clean"
DIRECTORIO_RECURSOS = RAIZ_ETL / "resources"
DIRECTORIO_PROCESADO = RAIZ_ETL / "data-processed"
DIRECTORIO_DATOS_BACKEND = RAIZ_REPOSITORIO / "backend" / "data"
DIRECTORIO_DATOS_STREAMLIT = RAIZ_REPOSITORIO / "streamlit-app" / "data"
DIRECTORIO_ASSETS_MOVIL = RAIZ_REPOSITORIO / "mobile" / "assets" / "data"

FICHERO_REGLAS = "Tipos de actividades - TenerifeLifeScore.xlsx"
FICHERO_MUNICIPIOS = "municipios-tenerife.geojson"
FICHERO_GRID = "grid_tenerife.geojson"
FICHERO_CONFIGURACION = "diccionario_config.json"
FICHERO_PUNTOS_INTERES = "puntos_maestros.geojson"
FICHERO_TABLA_MAESTRA = "tabla_maestra.geojson"
FICHERO_TABLA_SATURADA = "tabla_saturada.geojson"
FICHERO_TABLA_SATURADA_SUAVIZADA = "tabla_saturada_suavizada.geojson"


@dataclass(frozen=True)
class RutasPipeline:
    ruta_municipios: Path
    ruta_reglas: Path
    directorio_limpio: Path
    directorio_procesado: Path
    destinos_por_fichero: dict[str, tuple[Path, ...]]

    @classmethod
    def predeterminadas(cls) -> RutasPipeline:
        directorios_aplicacion = (DIRECTORIO_DATOS_BACKEND, DIRECTORIO_DATOS_STREAMLIT)
        return cls(
            ruta_municipios=DIRECTORIO_RAW / FICHERO_MUNICIPIOS,
            ruta_reglas=DIRECTORIO_RECURSOS / FICHERO_REGLAS,
            directorio_limpio=DIRECTORIO_LIMPIO,
            directorio_procesado=DIRECTORIO_PROCESADO,
            destinos_por_fichero={
                FICHERO_GRID: (DIRECTORIO_ASSETS_MOVIL,),
                FICHERO_CONFIGURACION: directorios_aplicacion,
                FICHERO_PUNTOS_INTERES: directorios_aplicacion,
                FICHERO_TABLA_SATURADA_SUAVIZADA: directorios_aplicacion,
            },
        )
