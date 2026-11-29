import 'package:tenerife_lifescore/core/domain/arbol_configuracion.dart';
import 'package:tenerife_lifescore/core/domain/estado_preferencias.dart';
import 'package:tenerife_lifescore/core/domain/resultados.dart';

abstract class RepositorioLifeScore {
  Future<ArbolConfiguracion> obtenerConfiguracion();

  Future<List<ResultadoHexagono>> calcularPuntuaciones(
    EstadoPreferencias preferencias,
  );

  Future<ResultadoPunto> analizarPunto({
    required double latitud,
    required double longitud,
    required EstadoPreferencias preferencias,
  });

  Future<String> explicarPunto({
    required double latitud,
    required double longitud,
    required EstadoPreferencias preferencias,
  });
}
