from bisect import bisect_left

from lifescore_core.domain.constantes import PUNTUACION_MAXIMA, PUNTUACION_MINIMA

ColorRGB = tuple[int, int, int]

GRADIENTE_PUNTUACION: tuple[tuple[float, ColorRGB], ...] = (
    (0.0, (255, 60, 60)),
    (1.5, (255, 160, 0)),
    (4.0, (255, 220, 0)),
    (7.0, (50, 200, 80)),
    (10.0, (0, 110, 255)),
)

_UMBRALES_GRADIENTE = tuple(umbral for umbral, _ in GRADIENTE_PUNTUACION[1:])


def color_para_puntuacion(puntuacion: float) -> str:
    valor = max(PUNTUACION_MINIMA, min(PUNTUACION_MAXIMA, float(puntuacion)))
    indice = bisect_left(_UMBRALES_GRADIENTE, valor)
    umbral_inferior, color_inferior = GRADIENTE_PUNTUACION[indice]
    umbral_superior, color_superior = GRADIENTE_PUNTUACION[indice + 1]
    fraccion = (valor - umbral_inferior) / (umbral_superior - umbral_inferior)
    rgb = [
        int(inicio + (fin - inicio) * fraccion)
        for inicio, fin in zip(color_inferior, color_superior, strict=True)
    ]
    return "#{:02x}{:02x}{:02x}".format(*rgb)
