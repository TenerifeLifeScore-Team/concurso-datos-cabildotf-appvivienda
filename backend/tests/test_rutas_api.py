from backend.app.adapters.ai.generador_resumen_groq import MENSAJE_SISTEMA
from lifescore_core.application.redactar_resumen_zona import MENSAJE_SIN_DATOS


def test_raiz_devuelve_estado_en_linea(cliente):
    respuesta = cliente.get("/")

    assert respuesta.status_code == 200
    assert respuesta.json() == {
        "status": "Online",
        "msg": "Bienvenido a la API de Tenerife LifeScore",
    }


def test_config_devuelve_jerarquia_de_actividades(cliente):
    respuesta = cliente.get("/config")

    assert respuesta.status_code == 200
    assert respuesta.json() == {
        "Servicios": {
            "Salud vital": [{"label": "Farmacias", "ids": ["farmacia"]}],
        },
        "Ocio": {
            "Bares": [{"label": "Bares", "ids": ["bar"]}],
        },
    }


def test_calcula_puntuaciones_de_todos_los_hexagonos(cliente):
    respuesta = cliente.post(
        "/calculate",
        json={"sliders": {}, "checks": {}},
    )

    assert respuesta.status_code == 200
    assert respuesta.json() == [
        {"hex_id": "h1", "score_final": 5.0, "color": "#bad51a"},
    ]


def test_calcula_puntuacion_de_un_punto_con_su_desglose(cliente):
    respuesta = cliente.post(
        "/calculate-point",
        json={"sliders": {}, "checks": {}, "lat": 28.3, "lon": -16.55},
    )

    assert respuesta.status_code == 200
    cuerpo = respuesta.json()
    assert cuerpo["score"] == 6.25
    assert cuerpo["detalles"]["farmacia"] == 1.2
    assert cuerpo["detalles"]["bar"] == 0.25


def test_explica_un_punto_con_ia(cliente, proveedor_falso):
    respuesta = cliente.post(
        "/explain-point",
        json={"sliders": {}, "checks": {}, "lat": 28.3, "lon": -16.55},
    )

    assert respuesta.status_code == 200
    assert respuesta.json() == {"resumen_ia": "Resumen de prueba."}
    assert len(proveedor_falso.solicitudes) == 1
    assert proveedor_falso.solicitudes[0].puntuacion == 6.25


def test_explica_un_punto_sin_datos_sin_llamar_a_la_ia(cliente, proveedor_falso):
    respuesta = cliente.post(
        "/explain-point",
        json={"sliders": {}, "checks": {}, "lat": 0.0, "lon": 0.0},
    )

    assert respuesta.status_code == 200
    assert respuesta.json() == {"resumen_ia": MENSAJE_SIN_DATOS}
    assert proveedor_falso.solicitudes == []


def test_peticion_con_latitud_fuera_de_rango_devuelve_error(cliente):
    respuesta = cliente.post(
        "/calculate-point",
        json={"sliders": {}, "checks": {}, "lat": 91.0, "lon": 0.0},
    )

    assert respuesta.status_code == 422


def test_el_mensaje_de_sistema_de_la_ia_menciona_tenerife(cliente, proveedor_falso):
    cliente.post(
        "/explain-point",
        json={"sliders": {}, "checks": {}, "lat": 28.3, "lon": -16.55},
    )

    assert "asesor inmobiliario experto en Tenerife" in MENSAJE_SISTEMA
