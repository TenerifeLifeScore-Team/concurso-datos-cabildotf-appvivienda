from etl.domain.construccion_grid import construir_grid_hexagonal
from utilidades_prueba import crear_municipios


def test_grid_devuelve_columnas_estandar():
    grid = construir_grid_hexagonal(crear_municipios())

    assert list(grid.columns) == ["hex_id", "municipio", "centroide", "geometry"]


def test_grid_asigna_identificadores_unicos():
    grid = construir_grid_hexagonal(crear_municipios())

    assert grid["hex_id"].is_unique
    assert grid["hex_id"].str.startswith("HEX_").all()


def test_grid_esta_en_sistema_geografico():
    grid = construir_grid_hexagonal(crear_municipios())

    assert grid.crs.to_epsg() == 4326


def test_grid_asigna_el_municipio_de_los_centroides_dentro_de_la_isla():
    grid = construir_grid_hexagonal(crear_municipios())

    municipios_asignados = set(grid["municipio"])
    assert municipios_asignados <= {"Municipio de prueba", "Desconocido"}
    assert "Municipio de prueba" in municipios_asignados


def test_grid_con_umbral_de_tierra_alto_genera_menos_hexagonos():
    grid_permisivo = construir_grid_hexagonal(crear_municipios(), porcentaje_tierra=0.1)
    grid_estricto = construir_grid_hexagonal(crear_municipios(), porcentaje_tierra=0.9)

    assert len(grid_estricto) < len(grid_permisivo)
    assert len(grid_estricto) > 0
