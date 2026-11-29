from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

GRUPO_POR_DEFECTO = "Otros"
MACRO_CATEGORIA_POR_DEFECTO = "Otros"
PESO_POR_DEFECTO = 1.0
LIMITE_POR_DEFECTO = 1.0


@dataclass(frozen=True)
class ActividadConfig:
    clave: str
    macro_categoria: str
    grupo_slider: str
    nombre_ui: str
    peso: float
    limite: float

    @classmethod
    def desde_diccionario(cls, clave: str, datos: Mapping[str, Any]) -> ActividadConfig:
        return cls(
            clave=clave,
            macro_categoria=str(datos.get("macro_categoria", MACRO_CATEGORIA_POR_DEFECTO)),
            grupo_slider=str(datos.get("grupo_slider", GRUPO_POR_DEFECTO)),
            nombre_ui=str(datos.get("nombre_ui", clave)),
            peso=float(datos.get("peso", PESO_POR_DEFECTO)),
            limite=float(datos.get("limite", LIMITE_POR_DEFECTO)),
        )

    def a_diccionario(self) -> dict[str, str | float]:
        return {
            "macro_categoria": self.macro_categoria,
            "grupo_slider": self.grupo_slider,
            "peso": self.peso,
            "limite": self.limite,
            "nombre_ui": self.nombre_ui,
        }


def serializar_configuracion(
    configuraciones: Mapping[str, ActividadConfig],
) -> dict[str, dict[str, str | float]]:
    return {config.clave: config.a_diccionario() for config in configuraciones.values()}
