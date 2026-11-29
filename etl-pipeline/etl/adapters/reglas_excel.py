from pathlib import Path

import pandas as pd

from etl.ports.lectura import LectorReglas

COLUMNAS_REGLAS = "B:F"
FILA_CABECERA = 1


class LectorReglasExcel(LectorReglas):
    def leer_hojas(self, ruta: Path) -> dict[str, pd.DataFrame]:
        return pd.read_excel(
            ruta,
            sheet_name=None,
            header=FILA_CABECERA,
            usecols=COLUMNAS_REGLAS,
        )
