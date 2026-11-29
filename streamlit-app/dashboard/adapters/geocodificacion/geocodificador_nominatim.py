from geopy.exc import GeocoderTimedOut, GeocoderUnavailable
from geopy.geocoders import Nominatim

from dashboard.logic.coordenadas import parsear_coordenadas
from dashboard.ports.geocodificador import Geocodificador

SUFIJO_GEOGRAFICO = ", Tenerife, Canarias, España"
TIMEOUT_SEGUNDOS = 10
AGENTE_POR_DEFECTO = "Tenerife_LifeScore_App"


class GeocodificadorNominatim(Geocodificador):
    def __init__(
        self,
        agente: str = AGENTE_POR_DEFECTO,
        geolocalizador: Nominatim | None = None,
    ) -> None:
        self._agente = agente
        self._geolocalizador = geolocalizador

    def obtener_coordenadas(self, texto: str) -> tuple[float, float] | None:
        entrada = str(texto).strip()
        if not entrada:
            return None
        parseadas = parsear_coordenadas(entrada)
        if parseadas is not None:
            return parseadas
        try:
            ubicacion = self._obtener_geolocalizador().geocode(
                f"{entrada}{SUFIJO_GEOGRAFICO}",
                timeout=TIMEOUT_SEGUNDOS,
            )
        except (GeocoderTimedOut, GeocoderUnavailable):
            return None
        if ubicacion is None:
            return None
        return (ubicacion.latitude, ubicacion.longitude)

    def _obtener_geolocalizador(self) -> Nominatim:
        if self._geolocalizador is None:
            self._geolocalizador = Nominatim(user_agent=self._agente)
        return self._geolocalizador
