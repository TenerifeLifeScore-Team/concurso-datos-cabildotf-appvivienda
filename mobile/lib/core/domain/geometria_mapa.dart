import 'package:latlong2/latlong.dart';

bool puntoDentroDePoligono(LatLng punto, List<LatLng> poligono) {
  var dentro = false;
  var indiceAnterior = poligono.length - 1;
  for (var indice = 0; indice < poligono.length; indice++) {
    final actual = poligono[indice];
    final anterior = poligono[indiceAnterior];
    final cruzaLatitud =
        (actual.latitude > punto.latitude) !=
        (anterior.latitude > punto.latitude);
    final dentroDeLongitud =
        punto.longitude <
        (anterior.longitude - actual.longitude) *
                (punto.latitude - actual.latitude) /
                (anterior.latitude - actual.latitude) +
            actual.longitude;
    if (cruzaLatitud && dentroDeLongitud) {
      dentro = !dentro;
    }
    indiceAnterior = indice;
  }
  return dentro;
}

int indiceHexagonoTocado(LatLng punto, List<List<LatLng>> contornos) {
  for (var indice = 0; indice < contornos.length; indice++) {
    if (puntoDentroDePoligono(punto, contornos[indice])) {
      return indice;
    }
  }
  return -1;
}
