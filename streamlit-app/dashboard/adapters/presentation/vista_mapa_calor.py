import pandas as pd
import pydeck as pdk
import streamlit as st

from dashboard import datos
from lifescore_core.application.calcular_mapa_calor import calcular_mapa_calor
from lifescore_core.domain.models.actividad_config import ActividadConfig
from lifescore_core.domain.models.preferencias_usuario import PreferenciasUsuario
from lifescore_core.domain.models.resultados import PuntuacionHexagono

LATITUD_VISTA = 28.30
LONGITUD_VISTA = -16.55
ZOOM_VISTA = 9
OPACIDAD_CAPA = 0.8

CLAVE_SESION_PUNTUACIONES = "puntuaciones_hexagonos"
COLUMNA_COLOR = "fill_color"


def dibujar(
    configuraciones: dict[str, ActividadConfig],
    preferencias: PreferenciasUsuario,
    boton_calcular: bool,
) -> None:
    if boton_calcular:
        with st.spinner("Calculando LifeScore para toda la isla... 🧮"):
            resultados = calcular_mapa_calor(
                datos.cargar_repositorio_hexagonos(),
                configuraciones,
                preferencias,
            )
            st.session_state[CLAVE_SESION_PUNTUACIONES] = resultados

    resultados = st.session_state.get(CLAVE_SESION_PUNTUACIONES)
    if resultados is None:
        st.info("👈 Ajusta tus preferencias en el menú lateral y pulsa 'Calcular LifeScore'.")
        return

    with st.spinner("Pintando el mapa... 🗺️"):
        st.pydeck_chart(_construir_mapa(resultados), width="stretch")


def _construir_mapa(resultados: list[PuntuacionHexagono]) -> pdk.Deck:
    puntuaciones = pd.DataFrame(
        {
            "hex_id": [resultado.identificador for resultado in resultados],
            "score_final": [resultado.puntuacion for resultado in resultados],
            COLUMNA_COLOR: [convertir_color_a_rgb(resultado.color) for resultado in resultados],
        }
    )
    capa_datos = datos.cargar_geometrias_hexagonos().merge(puntuaciones, on="hex_id")

    capa_hexagonos = pdk.Layer(
        "GeoJsonLayer",
        data=capa_datos[["geometry", "score_final", COLUMNA_COLOR, "hex_id"]],
        opacity=OPACIDAD_CAPA,
        stroked=False,
        filled=True,
        get_fill_color=COLUMNA_COLOR,
        pickable=True,
        auto_highlight=True,
    )
    vista = pdk.ViewState(
        latitude=LATITUD_VISTA,
        longitude=LONGITUD_VISTA,
        zoom=ZOOM_VISTA,
        pitch=0,
    )
    return pdk.Deck(
        layers=[capa_hexagonos],
        initial_view_state=vista,
        tooltip={
            "html": "<b>LifeScore:</b> {score_final}/10",
            "style": {"backgroundColor": "steelblue", "color": "white"},
        },
        map_style="mapbox://styles/mapbox/light-v9",
    )


def convertir_color_a_rgb(color: str) -> list[int]:
    return [int(color[indice : indice + 2], 16) for indice in (1, 3, 5)]
