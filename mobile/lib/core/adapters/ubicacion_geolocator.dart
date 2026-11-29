import 'package:geolocator/geolocator.dart';
import 'package:latlong2/latlong.dart';

import 'package:tenerife_lifescore/core/ports/servicio_ubicacion.dart';

class UbicacionGeolocator implements ServicioUbicacion {
  @override
  Future<ResultadoUbicacion> obtenerPosicionActual() async {
    final servicioActivo = await Geolocator.isLocationServiceEnabled();
    if (!servicioActivo) {
      return const ResultadoUbicacion(
        estado: EstadoUbicacion.servicioDesactivado,
      );
    }
    var permiso = await Geolocator.checkPermission();
    if (permiso == LocationPermission.denied) {
      permiso = await Geolocator.requestPermission();
    }
    if (permiso == LocationPermission.denied ||
        permiso == LocationPermission.deniedForever) {
      return const ResultadoUbicacion(estado: EstadoUbicacion.permisoDenegado);
    }
    final posicion = await Geolocator.getCurrentPosition();
    return ResultadoUbicacion(
      estado: EstadoUbicacion.obtenida,
      posicion: LatLng(posicion.latitude, posicion.longitude),
    );
  }
}
