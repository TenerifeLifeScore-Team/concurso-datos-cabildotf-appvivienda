from pathlib import Path

import pytest
from etl.config import (
    FICHERO_CONFIGURACION,
    FICHERO_GRID,
    FICHERO_PUNTOS_INTERES,
    FICHERO_TABLA_SATURADA_SUAVIZADA,
    RutasPipeline,
)
from utilidades_prueba import preparar_entradas


@pytest.fixture
def rutas_pipeline(tmp_path: Path) -> RutasPipeline:
    rutas = preparar_entradas(tmp_path)
    destinos = {
        FICHERO_GRID: (tmp_path / "movil" / "assets" / "data",),
        FICHERO_CONFIGURACION: (tmp_path / "backend" / "data",),
        FICHERO_PUNTOS_INTERES: (tmp_path / "streamlit" / "data",),
        FICHERO_TABLA_SATURADA_SUAVIZADA: (tmp_path / "streamlit" / "data",),
    }
    return RutasPipeline(
        ruta_municipios=rutas["ruta_municipios"],
        ruta_reglas=rutas["ruta_reglas"],
        directorio_limpio=rutas["directorio_limpio"],
        directorio_procesado=rutas["directorio_procesado"],
        destinos_por_fichero=destinos,
    )
