from collections.abc import Mapping

import pandas as pd

from lifescore_core.domain.models.actividad_config import ActividadConfig

COLUMNA_GRUPO = "grupo"
COLUMNA_ACTIVIDAD = "actividad"
COLUMNA_PESO = "peso"
COLUMNA_LIMITE = "limite"
COLUMNA_NOMBRE_UI = "nombre_web"
COLUMNAS_HOJA = [COLUMNA_GRUPO, COLUMNA_ACTIVIDAD, COLUMNA_PESO, COLUMNA_LIMITE, COLUMNA_NOMBRE_UI]
FILA_ADICIONAL = 0
MACRO_CATEGORIA_POR_DEFECTO = "Otros"

MACRO_CATEGORIA_POR_GRUPO: dict[str, str] = {
    "Salud vital": "Servicios básicos",
    "Salud especializada": "Servicios básicos",
    "Educación": "Servicios básicos",
    "Transporte público": "Servicios básicos",
    "Alimentación y Despensa": "Consumo y vida diaria",
    "Cuidado Personal y Salud": "Consumo y vida diaria",
    "Hogar y Bricolaje": "Consumo y vida diaria",
    "Moda y Shopping": "Consumo y vida diaria",
    "Cultura": "Ocio y estilo de vida",
    "Ocio, Hobbies y Tecnología": "Ocio y estilo de vida",
    "Mascotas": "Ocio y estilo de vida",
    "Centros Deportivos": "Ocio y estilo de vida",
    "Naturaleza": "Ocio y estilo de vida",
    "Camping": "Ocio y estilo de vida",
    "Cafeterías y Mañaneo": "Restauración y socialización",
    "Casual, Fast Food y Bares de Paso": "Restauración y socialización",
    "Gastronomía y Guachinches": "Restauración y socialización",
    "Vida Nocturna y Copas": "Restauración y socialización",
    "Parques": "Restauración y socialización",
}


def construir_diccionario_actividades(
    hojas: Mapping[str, pd.DataFrame],
) -> dict[str, ActividadConfig]:
    configuraciones: dict[str, ActividadConfig] = {}
    for hoja in hojas.values():
        for fila in _normalizar_hoja(hoja).itertuples(index=False):
            clave = str(fila.actividad).strip()
            grupo = str(fila.grupo).strip()
            configuraciones[clave] = ActividadConfig(
                clave=clave,
                macro_categoria=MACRO_CATEGORIA_POR_GRUPO.get(grupo, MACRO_CATEGORIA_POR_DEFECTO),
                grupo_slider=grupo,
                nombre_ui=_nombre_ui(fila.nombre_web, clave),
                peso=float(fila.peso),
                limite=float(fila.limite),
            )
    return configuraciones


def _normalizar_hoja(hoja: pd.DataFrame) -> pd.DataFrame:
    datos = hoja.drop(index=FILA_ADICIONAL).reset_index(drop=True)
    datos.columns = COLUMNAS_HOJA
    datos[COLUMNA_GRUPO] = datos[COLUMNA_GRUPO].ffill()
    return datos.dropna(subset=[COLUMNA_ACTIVIDAD])


def _nombre_ui(nombre_web, actividad: str) -> str:
    if pd.isna(nombre_web) or str(nombre_web).strip() == "":
        return actividad
    return str(nombre_web).strip()
