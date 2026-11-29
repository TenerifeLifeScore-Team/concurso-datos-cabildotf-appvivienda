import 'dart:convert';

import 'package:http/http.dart' as http;
import 'package:tenerife_lifescore/config/parametros_app.dart';
import 'package:tenerife_lifescore/core/domain/arbol_configuracion.dart';
import 'package:tenerife_lifescore/core/domain/estado_preferencias.dart';
import 'package:tenerife_lifescore/core/domain/resultados.dart';
import 'package:tenerife_lifescore/core/ports/repositorio_lifescore.dart';

class RepositorioLifeScoreHttp implements RepositorioLifeScore {
  RepositorioLifeScoreHttp({
    required http.Client cliente,
    this.urlBase = urlApiLifeScore,
  }) : _cliente = cliente;

  final http.Client _cliente;
  final String urlBase;

  @override
  Future<ArbolConfiguracion> obtenerConfiguracion() async {
    final respuesta = await _cliente.get(Uri.parse('$urlBase/config'));
    _comprobarExitosa(respuesta, 'configuración');
    final datos = _decodificar(respuesta) as Map<String, dynamic>;
    return parsearArbolConfiguracion(datos);
  }

  @override
  Future<List<ResultadoHexagono>> calcularPuntuaciones(
    EstadoPreferencias preferencias,
  ) async {
    final respuesta = await _cliente.post(
      Uri.parse('$urlBase/calculate'),
      headers: cabeceraJson,
      body: json.encode(cuerpoPreferencias(preferencias)),
    );
    _comprobarExitosa(respuesta, 'cálculo del mapa');
    final lista = _decodificar(respuesta) as List<dynamic>;
    return lista
        .map(
          (elemento) =>
              ResultadoHexagono.desdeJson(elemento as Map<String, dynamic>),
        )
        .toList();
  }

  @override
  Future<ResultadoPunto> analizarPunto({
    required double latitud,
    required double longitud,
    required EstadoPreferencias preferencias,
  }) async {
    final respuesta = await _cliente.post(
      Uri.parse('$urlBase/calculate-point'),
      headers: cabeceraJson,
      body: json.encode({
        ...cuerpoPreferencias(preferencias),
        'lat': latitud,
        'lon': longitud,
      }),
    );
    _comprobarExitosa(respuesta, 'análisis del punto');
    return ResultadoPunto.desdeJson(
      _decodificar(respuesta) as Map<String, dynamic>,
    );
  }

  @override
  Future<String> explicarPunto({
    required double latitud,
    required double longitud,
    required EstadoPreferencias preferencias,
  }) async {
    final respuesta = await _cliente
        .post(
          Uri.parse('$urlBase/explain-point'),
          headers: cabeceraJson,
          body: json.encode({
            ...cuerpoPreferencias(preferencias),
            'lat': latitud,
            'lon': longitud,
          }),
        )
        .timeout(limiteExplicacionIa);
    if (respuesta.statusCode != 200) {
      return mensajeErrorIa;
    }
    final datos = _decodificar(respuesta) as Map<String, dynamic>;
    return datos['resumen_ia'] as String;
  }

  Map<String, dynamic> cuerpoPreferencias(EstadoPreferencias preferencias) {
    return {'sliders': preferencias.sliders, 'checks': preferencias.checks};
  }

  dynamic _decodificar(http.Response respuesta) {
    return json.decode(utf8.decode(respuesta.bodyBytes));
  }

  void _comprobarExitosa(http.Response respuesta, String operacion) {
    if (respuesta.statusCode != 200) {
      throw Exception('Error en $operacion: ${respuesta.statusCode}');
    }
  }
}

const Map<String, String> cabeceraJson = {'Content-Type': 'application/json'};
