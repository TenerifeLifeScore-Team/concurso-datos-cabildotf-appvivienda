import re
from collections.abc import Mapping

EXPRESION_COORDENADAS = r"^\s*\(?\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)?\s*$"
LIMITE_LATITUD = 90.0
LIMITE_LONGITUD = 180.0


def parsear_coordenadas(texto: str) -> tuple[float, float] | None:
    coincidencia = re.match(EXPRESION_COORDENADAS, texto)
    if not coincidencia:
        return None
    latitud = float(coincidencia.group(1))
    longitud = float(coincidencia.group(2))
    if not -LIMITE_LATITUD <= latitud <= LIMITE_LATITUD:
        return None
    if not -LIMITE_LONGITUD <= longitud <= LIMITE_LONGITUD:
        return None
    return latitud, longitud


def ordenar_conteo(conteo: Mapping[str, float]) -> dict[str, float]:
    redondeado = {clave: round(valor, 2) for clave, valor in conteo.items() if valor > 0}
    return dict(sorted(redondeado.items(), key=lambda par: par[1], reverse=True))
