def test_la_aplicacion_arranca_sin_errores(app_streamlit):
    app_streamlit.run()

    assert not app_streamlit.exception
    assert app_streamlit.radio[0].options == [
        "Visión general del modelo",
        "Zona específica",
    ]


def test_muestra_aviso_hasta_que_se_calcula_el_mapa(app_streamlit):
    app_streamlit.run()

    avisos = [elemento.value for elemento in app_streamlit.info]
    assert any("Calcular LifeScore" in aviso for aviso in avisos)


def test_al_calcular_puntuaciones_se_pinta_el_mapa(app_streamlit):
    app_streamlit.run()
    boton = next(boton for boton in app_streamlit.button if "Calcular LifeScore" in boton.label)

    boton.click().run()

    assert not app_streamlit.exception
    assert app_streamlit.info == []


def test_cambia_a_la_vista_de_zona_especifica(app_streamlit):
    app_streamlit.run()

    app_streamlit.radio[0].set_value("Zona específica").run()

    assert not app_streamlit.exception
    entradas = [entrada.label for entrada in app_streamlit.text_input]
    assert any("Buscar dirección" in etiqueta for etiqueta in entradas)
