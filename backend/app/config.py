import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

RAIZ_REPOSITORIO = Path(__file__).resolve().parents[2]
DIRECTORIO_DATOS_POR_DEFECTO = RAIZ_REPOSITORIO / "backend" / "data"

FICHERO_CONFIGURACION = "diccionario_config.json"
FICHERO_HEXAGONOS = "tabla_saturada_suavizada.geojson"
FICHERO_PUNTOS_INTERES = "puntos_maestros.geojson"

ORIGENES_CORS_POR_DEFECTO = "*"
MODELO_RESUMEN_POR_DEFECTO = "openai/gpt-oss-120b"


@dataclass(frozen=True)
class ConfiguracionAplicacion:
    directorio_datos: Path
    origenes_cors: tuple[str, ...]
    clave_api_groq: str | None
    modelo_resumen: str

    @property
    def ruta_configuracion(self) -> Path:
        return self.directorio_datos / FICHERO_CONFIGURACION

    @property
    def ruta_hexagonos(self) -> Path:
        return self.directorio_datos / FICHERO_HEXAGONOS

    @property
    def ruta_puntos_interes(self) -> Path:
        return self.directorio_datos / FICHERO_PUNTOS_INTERES


def cargar_configuracion() -> ConfiguracionAplicacion:
    load_dotenv(RAIZ_REPOSITORIO / ".env")
    return ConfiguracionAplicacion(
        directorio_datos=Path(os.getenv("DIRECTORIO_DATOS") or DIRECTORIO_DATOS_POR_DEFECTO),
        origenes_cors=tuple(
            origen.strip()
            for origen in os.getenv("ORIGENES_CORS", ORIGENES_CORS_POR_DEFECTO).split(",")
        ),
        clave_api_groq=os.getenv("GROQ_API_KEY"),
        modelo_resumen=os.getenv("MODELO_RESUMEN_IA") or MODELO_RESUMEN_POR_DEFECTO,
    )
