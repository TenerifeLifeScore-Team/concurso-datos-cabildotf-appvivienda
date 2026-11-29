from etl.domain.unificacion_puntos import unificar_puntos
from utilidades_prueba import crear_capa_puntos


def test_renombra_la_columna_tipo_como_actividad():
    capa = crear_capa_puntos(["farmacia"], [(-16.55, 28.3)])

    unificado = unificar_puntos([capa])

    assert "actividad" in unificado.columns
    assert "tipo" not in unificado.columns
    assert unificado["actividad"].tolist() == ["farmacia"]


def test_conserva_todos_los_puntos_de_todas_las_capas():
    primera = crear_capa_puntos(["farmacia", "bar"], [(-16.55, 28.3), (-16.54, 28.3)])
    segunda = crear_capa_puntos(["mascotas"], [(-16.53, 28.3)])

    unificado = unificar_puntos([primera, segunda])

    assert len(unificado) == 3


def test_proyecta_al_sistema_metrico_de_metros():
    capa = crear_capa_puntos(["farmacia"], [(-16.55, 28.3)])

    unificado = unificar_puntos([capa])

    assert unificado.crs.to_epsg() == 32628
    x, y = unificado.geometry.iloc[0].x, unificado.geometry.iloc[0].y
    assert 300_000 < x < 450_000
    assert 3_000_000 < y < 3_300_000
