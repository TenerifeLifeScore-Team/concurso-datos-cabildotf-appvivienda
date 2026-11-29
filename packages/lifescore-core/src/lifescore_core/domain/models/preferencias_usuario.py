from collections.abc import Mapping
from dataclasses import dataclass, field

from lifescore_core.domain.constantes import SLIDER_POR_DEFECTO


@dataclass(frozen=True)
class PreferenciasUsuario:
    sliders: Mapping[str, float] = field(default_factory=dict)
    checks: Mapping[str, bool] = field(default_factory=dict)

    def peso_grupo(self, grupo: str) -> float:
        return float(self.sliders.get(grupo, SLIDER_POR_DEFECTO))

    def actividad_activada(self, clave: str) -> bool:
        return bool(self.checks.get(clave, True))
