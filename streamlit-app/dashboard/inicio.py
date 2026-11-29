import streamlit as st

from dashboard.adapters.presentation import (
    barra_lateral,
    vista_mapa_calor,
    vista_zona_especifica,
)
from dashboard.datos import cargar_configuraciones, geocodificador
from lifescore_core.application.obtener_configuracion_ui import construir_configuracion_ui

VISTA_MODELO = "Visión general del modelo"
VISTA_ZONA = "Zona específica"
OPCIONES_VISTA = [VISTA_MODELO, VISTA_ZONA]

ESTILOS = """
[data-testid="stSidebar"][aria-expanded="true"] {
    min-width: 33vw;
    max-width: 33vw;
}
[data-testid="stMain"] {
    overflow-y: auto !important;
}
.block-container {
    padding-top: 3rem !important;
    padding-bottom: 0rem !important;
    max-height: 100vh;
}
div[data-testid="stDeckGlJsonChart"] {
    height: calc(100vh - 180px) !important;
    min-height: 500px !important;
}
div[data-testid="stDeckGlJsonChart"] > div {
    height: 100% !important;
}
"""


def ejecutar() -> None:
    st.set_page_config(
        page_title="Tenerife LifeScore",
        page_icon="🏝️",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    st.markdown(ESTILOS, unsafe_allow_html=True)

    configuraciones = cargar_configuraciones()
    jerarquia = construir_configuracion_ui(configuraciones)
    preferencias, boton_calcular = barra_lateral.dibujar(jerarquia)

    vista = st.radio("Vista", OPCIONES_VISTA, horizontal=True, label_visibility="collapsed")
    if vista == VISTA_ZONA:
        vista_zona_especifica.dibujar(configuraciones, preferencias, geocodificador())
    else:
        vista_mapa_calor.dibujar(configuraciones, preferencias, boton_calcular)
