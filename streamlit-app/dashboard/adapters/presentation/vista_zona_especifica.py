import streamlit as st

from dashboard import datos
from dashboard.logic.coordenadas import ordenar_conteo
from dashboard.ports.geocodificador import Geocodificador
from lifescore_core.application.analizar_punto import analizar_punto
from lifescore_core.domain.models.actividad_config import ActividadConfig
from lifescore_core.domain.models.preferencias_usuario import PreferenciasUsuario

MENSAJE_SIN_UBICACION = (
    "No hemos podido localizar ese punto. Revisa la dirección o intenta usar "
    "coordenadas exactas separadas por una coma."
)
TEXTO_FORMATOS = """
    Escriba la dirección a mano o, para una **PRECISIÓN ABSOLUTA**, ingrese las coordenadas
    directamente (por ejemplo, copiándolas de Google Maps).
    * **Formato calle:** Calle Castillo 10, Santa Cruz
    * **Formato coordenadas:** `28.4668, -16.2499`
"""


def dibujar(
    configuraciones: dict[str, ActividadConfig],
    preferencias: PreferenciasUsuario,
    geocodificador: Geocodificador,
) -> None:
    st.write("### Análisis de Zona al Detalle")
    st.markdown(TEXTO_FORMATOS)

    columna_entrada, columna_boton = st.columns([3, 1])
    with columna_entrada:
        texto = st.text_input("📍 Buscar dirección o coordenadas (Lat, Lon)...")
    with columna_boton:
        st.markdown(
            "<div style='margin-top: 28px;'></div>",
            unsafe_allow_html=True,
        )
        boton_escanear = st.button("Escanear Zona 🎯", use_container_width=True)

    if not boton_escanear or not texto:
        return

    with st.spinner("Localizando el punto exacto..."):
        coordenadas = geocodificador.obtener_coordenadas(texto)

    if coordenadas is None:
        st.error(MENSAJE_SIN_UBICACION)
        return

    latitud, longitud = coordenadas
    st.success(f"¡Punto de anclaje fijado en Lat: {latitud}, Lon: {longitud}!")

    with st.spinner("Desplegando radar espacial y escaneando locales... 📡"):
        resultado = analizar_punto(
            latitud,
            longitud,
            datos.cargar_repositorio_puntos(),
            configuraciones,
            preferencias,
        )

    st.divider()
    st.markdown("### 🏆 Resultado del Análisis")
    st.metric(
        label="LifeScore de esta ubicación exacta",
        value=f"{resultado.puntuacion} / 10",
    )
    with st.expander("📊 Ver desglose de locales cercanos (Conteo Efectivo)"):
        st.write(
            "*Nota: Los valores incluyen la Prima de Proximidad (ej: un local a 100m vale 1.2).*"
        )
        st.json(ordenar_conteo(resultado.conteo_efectivo))
