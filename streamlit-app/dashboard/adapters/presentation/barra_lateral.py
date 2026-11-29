import streamlit as st

from dashboard.logic.preferencias import JerarquiaConfiguracion, construir_preferencias
from lifescore_core.domain.models.preferencias_usuario import PreferenciasUsuario

VALOR_SLIDER_POR_DEFECTO = 3
VALOR_SLIDER_MINIMO = 0
VALOR_SLIDER_MAXIMO = 5


def dibujar(jerarquia: JerarquiaConfiguracion) -> tuple[PreferenciasUsuario, bool]:
    with st.sidebar:
        st.title("Tenerife LifeScore")
        with st.form("formulario_parametros"):
            sliders: dict[str, float] = {}
            estados_checks: dict[tuple[str, str], bool] = {}
            macros = list(jerarquia.keys())
            for tab, nombre_macro in zip(st.tabs(macros), macros, strict=True):
                with tab:
                    for grupo, items in jerarquia[nombre_macro].items():
                        sliders[grupo] = st.slider(
                            grupo,
                            min_value=VALOR_SLIDER_MINIMO,
                            max_value=VALOR_SLIDER_MAXIMO,
                            value=VALOR_SLIDER_POR_DEFECTO,
                            step=1,
                            key=f"slider_{grupo}",
                        )
                        with st.expander(f"Filtros de {grupo}"):
                            st.markdown(
                                "<small>Desmarca lo que no necesites:</small>",
                                unsafe_allow_html=True,
                            )
                            for item in items:
                                estado = st.checkbox(
                                    item["label"],
                                    value=True,
                                    key=f"check_{item['label']}_{grupo}",
                                )
                                estados_checks[(grupo, item["label"])] = estado
                        st.markdown(
                            "<div style='margin-bottom: 15px;'></div>",
                            unsafe_allow_html=True,
                        )
            st.divider()
            boton_calcular = st.form_submit_button(
                "Calcular LifeScore 🚀",
                use_container_width=True,
                type="primary",
            )

    preferencias = construir_preferencias(jerarquia, sliders, estados_checks)
    return preferencias, boton_calcular
