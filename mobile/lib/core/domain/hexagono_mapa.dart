import 'package:latlong2/latlong.dart';
import 'package:material_ui/material_ui.dart';
import 'package:tenerife_lifescore/config/parametros_app.dart';

class HexagonoMapa {
  const HexagonoMapa({
    required this.identificador,
    required this.contorno,
    required this.color,
    required this.municipio,
    required this.centroide,
  });

  final String identificador;
  final List<LatLng> contorno;
  final Color color;
  final String municipio;
  final String centroide;
}

List<HexagonoMapa> construirHexagonos({
  required Map<String, dynamic> geojson,
  required Map<String, String> coloresPorHexagono,
}) {
  final features = geojson['features'] as List<dynamic>;
  return features.map((feature) {
    final properties =
        (feature as Map<String, dynamic>)['properties'] as Map<String, dynamic>;
    final geometria = feature['geometry'] as Map<String, dynamic>;
    final anillo = (geometria['coordinates'] as List<dynamic>)[0] as List;
    final contorno = anillo.map((punto) {
      final coordenadas = punto as List<dynamic>;
      return LatLng(
        (coordenadas[1] as num).toDouble(),
        (coordenadas[0] as num).toDouble(),
      );
    }).toList();
    final colorHex =
        coloresPorHexagono[properties['hex_id'] as String] ??
        colorHexagonoSinDatos;
    return HexagonoMapa(
      identificador: properties['hex_id'] as String,
      contorno: contorno,
      color: Color(int.parse(colorHex.replaceFirst('#', '0xFF'))),
      municipio: properties['municipio'] as String? ?? '',
      centroide: properties['centroide'] as String? ?? '',
    );
  }).toList();
}

Map<String, String> mapaDeColores(List<Map<String, dynamic>> resultados) {
  final colores = <String, String>{};
  for (final resultado in resultados) {
    colores[resultado['hex_id'] as String] = resultado['color'] as String;
  }
  return colores;
}

Map<String, double> mapaDePuntuaciones(List<Map<String, dynamic>> resultados) {
  final puntuaciones = <String, double>{};
  for (final resultado in resultados) {
    final puntuacion = resultado['score_final'];
    if (puntuacion != null) {
      puntuaciones[resultado['hex_id'] as String] = (puntuacion as num)
          .toDouble();
    }
  }
  return puntuaciones;
}
