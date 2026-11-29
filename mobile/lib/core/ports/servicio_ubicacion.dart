import 'package:latlong2/latlong.dart';

enum EstadoUbicacion { obtenida, servicioDesactivado, permisoDenegado }

class ResultadoUbicacion {
  const ResultadoUbicacion({required this.estado, this.posicion});

  final EstadoUbicacion estado;
  final LatLng? posicion;
}

abstract class ServicioUbicacion {
  Future<ResultadoUbicacion> obtenerPosicionActual();
}
