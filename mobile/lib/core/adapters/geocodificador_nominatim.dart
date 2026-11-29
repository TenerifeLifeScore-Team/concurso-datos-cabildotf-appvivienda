import 'dart:convert';

import 'package:http/http.dart' as http;
import 'package:latlong2/latlong.dart';

import 'package:tenerife_lifescore/config/parametros_app.dart';
import 'package:tenerife_lifescore/core/ports/geocodificador.dart';

const String _urlBaseNominatim = 'https://nominatim.openstreetmap.org';
const String _municipioPorDefecto = 'Tenerife';
const String _barrioPorDefecto = 'Zona';
const String _nombreSinDatos = 'Zona seleccionada';
const String _sufijoBusqueda = ', Tenerife';

class GeocodificadorNominatim implements Geocodificador {
  GeocodificadorNominatim({required http.Client cliente}) : _cliente = cliente;

  final http.Client _cliente;

  @override
  Future<String> nombreDeZona({
    required double latitud,
    required double longitud,
    String? municipioPreferido,
  }) async {
    try {
      final uri = Uri.parse(
        '$_urlBaseNominatim/reverse'
        '?lat=$latitud&lon=$longitud&format=json&zoom=14&addressdetails=1',
      );
      final respuesta = await _cliente.get(
        uri,
        headers: {'User-Agent': agenteUsuarioNominatim},
      );
      if (respuesta.statusCode != 200) {
        return _nombreSinDatos;
      }
      final datos =
          json.decode(utf8.decode(respuesta.bodyBytes)) as Map<String, dynamic>;
      final direccion = datos['address'] as Map<String, dynamic>?;
      if (direccion == null) {
        return _nombreSinDatos;
      }
      return _formularNombre(direccion, municipioPreferido);
    } on Exception {
      return _nombreSinDatos;
    }
  }

  @override
  Future<LatLng?> buscarDireccion(String consulta) async {
    if (consulta.trim().isEmpty) {
      return null;
    }
    try {
      final consultaCompleta = Uri.encodeQueryComponent(
        '$consulta$_sufijoBusqueda',
      );
      final uri = Uri.parse(
        '$_urlBaseNominatim/search?q=$consultaCompleta&format=json&limit=1',
      );
      final respuesta = await _cliente.get(
        uri,
        headers: {'User-Agent': agenteUsuarioNominatim},
      );
      if (respuesta.statusCode != 200) {
        return null;
      }
      final resultados =
          json.decode(utf8.decode(respuesta.bodyBytes)) as List<dynamic>;
      if (resultados.isEmpty) {
        return null;
      }
      final primero = resultados.first as Map<String, dynamic>;
      return LatLng(
        double.parse(primero['lat'] as String),
        double.parse(primero['lon'] as String),
      );
    } on Exception {
      return null;
    }
  }

  String _formularNombre(
    Map<String, dynamic> direccion,
    String? municipioPreferido,
  ) {
    final barrio =
        direccion['suburb'] ??
        direccion['neighbourhood'] ??
        direccion['quarter'] ??
        direccion['village'] ??
        _barrioPorDefecto;
    final municipio =
        municipioPreferido ??
        direccion['city'] ??
        direccion['town'] ??
        direccion['municipality'] ??
        _municipioPorDefecto;
    if (barrio != _barrioPorDefecto && barrio != municipio) {
      return '$barrio ($municipio)';
    }
    return 'Zona en $municipio';
  }
}
