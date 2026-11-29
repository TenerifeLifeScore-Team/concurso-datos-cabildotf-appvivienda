from pathlib import Path

from backend.app.config import (
    DIRECTORIO_DATOS_POR_DEFECTO,
    MODELO_RESUMEN_POR_DEFECTO,
    ConfiguracionAplicacion,
    cargar_configuracion,
)


def test_configuracion_lee_variables_de_entorno(monkeypatch, tmp_path):
    monkeypatch.setenv("DIRECTORIO_DATOS", str(tmp_path))
    monkeypatch.setenv("ORIGENES_CORS", "https://a.com, https://b.com")
    monkeypatch.setenv("MODELO_RESUMEN_IA", "modelo/personalizado")
    monkeypatch.setenv("GROQ_API_KEY", "clave-secreta")

    configuracion = cargar_configuracion()

    assert configuracion.directorio_datos == tmp_path
    assert configuracion.origenes_cors == ("https://a.com", "https://b.com")
    assert configuracion.modelo_resumen == "modelo/personalizado"
    assert configuracion.clave_api_groq == "clave-secreta"


def test_configuracion_usa_valores_por_defecto(monkeypatch):
    for variable in ("DIRECTORIO_DATOS", "ORIGENES_CORS", "MODELO_RESUMEN_IA", "GROQ_API_KEY"):
        monkeypatch.delenv(variable, raising=False)

    configuracion = cargar_configuracion()

    assert configuracion.directorio_datos == DIRECTORIO_DATOS_POR_DEFECTO
    assert configuracion.origenes_cors == ("*",)
    assert configuracion.modelo_resumen == MODELO_RESUMEN_POR_DEFECTO
    assert configuracion.clave_api_groq is None


def test_rutas_de_los_ficheros_de_datos():
    configuracion = ConfiguracionAplicacion(
        directorio_datos=Path("/datos"),
        origenes_cors=("*",),
        clave_api_groq=None,
        modelo_resumen="modelo",
    )

    assert configuracion.ruta_configuracion == Path("/datos/diccionario_config.json")
    assert configuracion.ruta_hexagonos == Path("/datos/tabla_saturada_suavizada.geojson")
    assert configuracion.ruta_puntos_interes == Path("/datos/puntos_maestros.geojson")
