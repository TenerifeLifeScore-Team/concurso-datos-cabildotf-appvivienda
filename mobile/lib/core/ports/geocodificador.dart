import 'package:latlong2/latlong.dart';

abstract class Geocodificador {
  Future<String> nombreDeZona({
    required double latitud,
    required double longitud,
    String? municipioPreferido,
  });

  Future<LatLng?> buscarDireccion(String consulta);
}
