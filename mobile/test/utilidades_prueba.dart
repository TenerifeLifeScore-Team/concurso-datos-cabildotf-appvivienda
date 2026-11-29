import 'package:latlong2/latlong.dart';
import 'package:tenerife_lifescore/config/dependencias_aplicacion.dart';
import 'package:tenerife_lifescore/core/domain/arbol_configuracion.dart';
import 'package:tenerife_lifescore/core/domain/estado_preferencias.dart';
import 'package:tenerife_lifescore/core/domain/item_configuracion.dart';
import 'package:tenerife_lifescore/core/domain/resultados.dart';
import 'package:tenerife_lifescore/core/ports/cargador_grid.dart';
import 'package:tenerife_lifescore/core/ports/geocodificador.dart';
import 'package:tenerife_lifescore/core/ports/registro_onboarding.dart';
import 'package:tenerife_lifescore/core/ports/repositorio_lifescore.dart';
import 'package:tenerife_lifescore/core/ports/servicio_conectividad.dart';
import 'package:tenerife_lifescore/core/ports/servicio_ubicacion.dart';

const ArbolConfiguracion arbolDeEjemplo = {
  'Servicios básicos': {
    'Salud vital': [
      ItemConfiguracion(etiqueta: 'Farmacias', identificadores: ['farmacia']),
    ],
  },
};

class RepositorioFalso implements RepositorioLifeScore {
  int peticionesMapa = 0;
  int peticionesPunto = 0;
  int peticionesExplicacion = 0;

  @override
  Future<ArbolConfiguracion> obtenerConfiguracion() async => arbolDeEjemplo;

  @override
  Future<List<ResultadoHexagono>> calcularPuntuaciones(
    EstadoPreferencias preferencias,
  ) async {
    peticionesMapa++;
    return [
      const ResultadoHexagono(
        identificador: 'HEX_0001',
        puntuacion: 5,
        color: '#ff9900',
      ),
    ];
  }

  @override
  Future<ResultadoPunto> analizarPunto({
    required double latitud,
    required double longitud,
    required EstadoPreferencias preferencias,
  }) async {
    peticionesPunto++;
    return const ResultadoPunto(puntuacion: 6.5, conteoEfectivo: {});
  }

  @override
  Future<String> explicarPunto({
    required double latitud,
    required double longitud,
    required EstadoPreferencias preferencias,
  }) async {
    peticionesExplicacion++;
    return 'Resumen de prueba de la zona.';
  }
}

class GeocodificadorFalso implements Geocodificador {
  int busquedas = 0;

  @override
  Future<String> nombreDeZona({
    required double latitud,
    required double longitud,
    String? municipioPreferido,
  }) async => 'Zona de prueba (Arona)';

  @override
  Future<LatLng?> buscarDireccion(String consulta) async {
    busquedas++;
    return const LatLng(28.46, -16.25);
  }
}

class UbicacionFalsa implements ServicioUbicacion {
  @override
  Future<ResultadoUbicacion> obtenerPosicionActual() async {
    return const ResultadoUbicacion(
      estado: EstadoUbicacion.obtenida,
      posicion: LatLng(28.4, -16.2),
    );
  }
}

class ConectividadFalsa implements ServicioConectividad {
  ConectividadFalsa({this.conectada = true});

  final bool conectada;

  @override
  Stream<bool> get hayConexion => Stream.value(conectada);
}

class GridFalso implements CargadorGrid {
  @override
  Future<Map<String, dynamic>> cargarGrid() async {
    return {
      'features': [
        {
          'properties': {
            'hex_id': 'HEX_0001',
            'municipio': 'Arona',
            'centroide': '28.26, -16.523',
          },
          'geometry': {
            'type': 'Polygon',
            'coordinates': [
              [
                [-17.5, 27.5],
                [-15.5, 27.5],
                [-15.5, 29.0],
                [-17.5, 29.0],
                [-17.5, 27.5],
              ],
            ],
          },
        },
      ],
    };
  }
}

class RegistroFalso implements RegistroOnboarding {
  bool visto = false;

  @override
  Future<bool> onboardingVisto() async => visto;

  @override
  Future<void> marcarOnboardingVisto() async {
    visto = true;
  }
}

DependenciasAplicacion crearDependencias({
  RepositorioLifeScore? repositorio,
  Geocodificador? geocodificador,
  ServicioUbicacion? ubicacion,
  ServicioConectividad? conectividad,
  RegistroOnboarding? registroOnboarding,
}) {
  return DependenciasAplicacion(
    repositorio: repositorio ?? RepositorioFalso(),
    geocodificador: geocodificador ?? GeocodificadorFalso(),
    ubicacion: ubicacion ?? UbicacionFalsa(),
    conectividad: conectividad ?? ConectividadFalsa(),
    cargadorGrid: GridFalso(),
    registroOnboarding: registroOnboarding ?? RegistroFalso(),
  );
}
