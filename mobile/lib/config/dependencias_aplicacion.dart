import 'package:http/http.dart' as http;
import 'package:shared_preferences/shared_preferences.dart';

import 'package:tenerife_lifescore/core/adapters/conectividad_internet.dart';
import 'package:tenerife_lifescore/core/adapters/geocodificador_nominatim.dart';
import 'package:tenerife_lifescore/core/adapters/grid_local_asset.dart';
import 'package:tenerife_lifescore/core/adapters/registro_onboarding_local.dart';
import 'package:tenerife_lifescore/core/adapters/repositorio_lifescore_http.dart';
import 'package:tenerife_lifescore/core/adapters/ubicacion_geolocator.dart';
import 'package:tenerife_lifescore/core/ports/cargador_grid.dart';
import 'package:tenerife_lifescore/core/ports/geocodificador.dart';
import 'package:tenerife_lifescore/core/ports/registro_onboarding.dart';
import 'package:tenerife_lifescore/core/ports/repositorio_lifescore.dart';
import 'package:tenerife_lifescore/core/ports/servicio_conectividad.dart';
import 'package:tenerife_lifescore/core/ports/servicio_ubicacion.dart';

class DependenciasAplicacion {
  const DependenciasAplicacion({
    required this.repositorio,
    required this.geocodificador,
    required this.ubicacion,
    required this.conectividad,
    required this.cargadorGrid,
    required this.registroOnboarding,
  });

  final RepositorioLifeScore repositorio;
  final Geocodificador geocodificador;
  final ServicioUbicacion ubicacion;
  final ServicioConectividad conectividad;
  final CargadorGrid cargadorGrid;
  final RegistroOnboarding registroOnboarding;

  static Future<DependenciasAplicacion> crear() async {
    final preferencias = await SharedPreferences.getInstance();
    return DependenciasAplicacion(
      repositorio: RepositorioLifeScoreHttp(cliente: http.Client()),
      geocodificador: GeocodificadorNominatim(cliente: http.Client()),
      ubicacion: UbicacionGeolocator(),
      conectividad: ConectividadInternet(),
      cargadorGrid: GridLocalAsset(),
      registroOnboarding: RegistroOnboardingLocal(preferencias: preferencias),
    );
  }
}
