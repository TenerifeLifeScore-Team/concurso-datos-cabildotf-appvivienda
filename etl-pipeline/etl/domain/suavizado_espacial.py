import geopandas as gpd
import pandas as pd

COLUMNA_IDENTIFICADOR = "hex_id"
COLUMNA_GEOMETRIA = "geometry"
PREFIJO_SATURADO = "sat_"
PESOS_ANILLOS: dict[int, float] = {0: 1.0, 1: 0.5, 2: 0.25}
AMORTIGUACION_GRADOS = 0.00001
DECIMALES_REDONDEO = 3


def aplicar_suavizado(tabla: gpd.GeoDataFrame) -> gpd.GeoDataFrame:
    columnas = [columna for columna in tabla.columns if columna.startswith(PREFIJO_SATURADO)]
    vecindad = calcular_vecindad(tabla)
    suavizados = suavizar_valores(tabla, columnas, vecindad)
    resultado = tabla[[COLUMNA_IDENTIFICADOR, COLUMNA_GEOMETRIA]].merge(
        suavizados, on=COLUMNA_IDENTIFICADOR, how="left"
    )
    for columna in columnas:
        resultado[columna] = resultado[columna].fillna(0).round(DECIMALES_REDONDEO)
    return gpd.GeoDataFrame(resultado, geometry=COLUMNA_GEOMETRIA, crs=tabla.crs)


def calcular_vecindad(tabla: gpd.GeoDataFrame) -> dict[str, set[str]]:
    amortiguado = tabla.copy()
    amortiguado[COLUMNA_GEOMETRIA] = tabla.geometry.buffer(AMORTIGUACION_GRADOS)
    cruces = gpd.sjoin(amortiguado, amortiguado, how="inner", predicate="intersects")
    vecindad: dict[str, set[str]] = {}
    for origen, destino in zip(
        cruces[f"{COLUMNA_IDENTIFICADOR}_left"],
        cruces[f"{COLUMNA_IDENTIFICADOR}_right"],
        strict=True,
    ):
        if origen != destino:
            vecindad.setdefault(origen, set()).add(destino)
    return vecindad


def suavizar_valores(
    tabla: gpd.GeoDataFrame,
    columnas: list[str],
    vecindad: dict[str, set[str]],
) -> pd.DataFrame:
    valores = tabla.set_index(COLUMNA_IDENTIFICADOR)[columnas].to_dict(orient="index")
    filas = []
    for identificador in tabla[COLUMNA_IDENTIFICADOR]:
        vecinos_1 = vecindad.get(identificador, set())
        vecinos_2: set[str] = set()
        for vecino in vecinos_1:
            vecinos_2.update(vecindad.get(vecino, set()))
        vecinos_2 -= vecinos_1
        vecinos_2.discard(identificador)

        acumulados = dict.fromkeys(columnas, 0.0)
        for anillo, vecinos in enumerate(({identificador}, vecinos_1, vecinos_2)):
            peso = PESOS_ANILLOS[anillo]
            for vecino in vecinos:
                for columna in columnas:
                    acumulados[columna] += valores[vecino][columna] * peso
        acumulados[COLUMNA_IDENTIFICADOR] = identificador
        filas.append(acumulados)
    return pd.DataFrame(filas)
