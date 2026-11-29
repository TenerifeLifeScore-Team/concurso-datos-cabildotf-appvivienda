import 'package:connectivity_plus/connectivity_plus.dart';

import 'package:tenerife_lifescore/core/ports/servicio_conectividad.dart';

class ConectividadInternet implements ServicioConectividad {
  @override
  Stream<bool> get hayConexion {
    return Connectivity().onConnectivityChanged.map(
      (resultados) => !resultados.every(
        (resultado) => resultado == ConnectivityResult.none,
      ),
    );
  }
}
