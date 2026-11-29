from types import SimpleNamespace

import pytest
from dashboard.adapters.geocodificacion.geocodificador_nominatim import (
    SUFIJO_GEOGRAFICO,
    GeocodificadorNominatim,
)
from geopy.exc import GeocoderTimedOut, GeocoderUnavailable


class GeolocalizadorFalso:
    def __init__(self, ubicacion=None, error=None) -> None:
        self.ubicacion = ubicacion
        self.error = error
        self.consultas: list[str] = []

    def geocode(self, texto: str, timeout: int):
        self.consultas.append(texto)
        if self.error is not None:
            raise self.error
        return self.ubicacion


def test_entrada_parseada_como_coordenadas_no_llama_al_geolocalizador():
    geolocalizador = GeolocalizadorFalso()
    geocodificador = GeocodificadorNominatim(geolocalizador=geolocalizador)

    coordenadas = geocodificador.obtener_coordenadas("28.4668, -16.2499")

    assert coordenadas == (28.4668, -16.2499)
    assert geolocalizador.consultas == []


def test_direccion_se_geocodia_con_el_sufijo_geografico():
    geolocalizador = GeolocalizadorFalso(ubicacion=SimpleNamespace(latitude=28.4, longitude=-16.2))
    geocodificador = GeocodificadorNominatim(geolocalizador=geolocalizador)

    coordenadas = geocodificador.obtener_coordenadas("Calle Castillo 10")

    assert coordenadas == (28.4, -16.2)
    assert geolocalizador.consultas == [f"Calle Castillo 10{SUFIJO_GEOGRAFICO}"]


def test_direccion_sin_resultado_devuelve_none():
    geocodificador = GeocodificadorNominatim(geolocalizador=GeolocalizadorFalso(ubicacion=None))

    assert geocodificador.obtener_coordenadas("calle inexistente") is None


@pytest.mark.parametrize("error", [GeocoderTimedOut(), GeocoderUnavailable()])
def test_fallo_del_geolocalizador_devuelve_none(error):
    geocodificador = GeocodificadorNominatim(geolocalizador=GeolocalizadorFalso(error=error))

    assert geocodificador.obtener_coordenadas("Calle Castillo 10") is None


def test_entrada_vacia_devuelve_none():
    geocodificador = GeocodificadorNominatim(geolocalizador=GeolocalizadorFalso(ubicacion=None))

    assert geocodificador.obtener_coordenadas("   ") is None
