from dashboard.logic.preferencias import construir_preferencias

JERARQUIA_EJEMPLO = {
    "Servicios": {
        "Salud vital": [
            {"label": "Farmacias", "ids": ["farmacia", "farmacia_guardia"]},
            {"label": "Hospitales", "ids": ["hospital"]},
        ]
    },
    "Ocio": {
        "Bares": [{"label": "Bares", "ids": ["bar"]}],
    },
}


def test_propaga_estado_de_un_item_a_sus_actividades():
    preferencias = construir_preferencias(
        JERARQUIA_EJEMPLO,
        {"Salud vital": 4.0, "Bares": 1.0},
        {("Salud vital", "Farmacias"): False},
    )

    assert preferencias.checks["farmacia"] is False
    assert preferencias.checks["farmacia_guardia"] is False
    assert preferencias.checks["hospital"] is True
    assert preferencias.checks["bar"] is True


def test_conserva_los_valores_de_los_sliders():
    preferencias = construir_preferencias(
        JERARQUIA_EJEMPLO,
        {"Salud vital": 5.0, "Bares": 0.0},
        {},
    )

    assert preferencias.sliders == {"Salud vital": 5.0, "Bares": 0.0}


def test_items_sin_estado_marcado_quedan_activados():
    preferencias = construir_preferencias(JERARQUIA_EJEMPLO, {}, {})

    assert all(preferencias.checks.values())
