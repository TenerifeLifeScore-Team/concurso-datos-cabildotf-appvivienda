import 'dart:convert';

import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:tenerife_lifescore/core/adapters/geocodificador_nominatim.dart';

void main() {
  GeocodificadorNominatim crearGeocodificador(MockClient cliente) {
    return GeocodificadorNominatim(cliente: cliente);
  }

  group('nombreDeZona', () {
    test('combina barrio y municipio cuando son distintos', () async {
      final geocodificador = crearGeocodificador(
        MockClient((peticion) async {
          expect(peticion.url.host, 'nominatim.openstreetmap.org');
          expect(peticion.url.path, '/reverse');
          return http.Response(
            json.encode({
              'address': {'suburb': 'Centro', 'city': 'Santa Cruz'},
            }),
            200,
          );
        }),
      );

      final nombre = await geocodificador.nombreDeZona(
        latitud: 28.46,
        longitud: -16.25,
      );

      expect(nombre, 'Centro (Santa Cruz)');
    });

    test('usa el municipio preferido del analisis', () async {
      final geocodificador = crearGeocodificador(
        MockClient(
          (peticion) async => http.Response(
            json.encode({
              'address': {'suburb': 'Centro', 'town': 'La Laguna'},
            }),
            200,
          ),
        ),
      );

      final nombre = await geocodificador.nombreDeZona(
        latitud: 28.46,
        longitud: -16.25,
        municipioPreferido: 'Arona',
      );

      expect(nombre, 'Centro (Arona)');
    });

    test('devuelve zona en municipio cuando no hay barrio', () async {
      final geocodificador = crearGeocodificador(
        MockClient(
          (peticion) async => http.Response(
            json.encode({
              'address': {'city': 'Santa Cruz'},
            }),
            200,
          ),
        ),
      );

      final nombre = await geocodificador.nombreDeZona(
        latitud: 28.46,
        longitud: -16.25,
      );

      expect(nombre, 'Zona en Santa Cruz');
    });

    test('devuelve nombre por defecto ante un fallo de red', () async {
      final geocodificador = crearGeocodificador(
        MockClient((peticion) async => http.Response('caido', 500)),
      );

      final nombre = await geocodificador.nombreDeZona(
        latitud: 28.46,
        longitud: -16.25,
      );

      expect(nombre, 'Zona seleccionada');
    });
  });

  group('buscarDireccion', () {
    test('devuelve las coordenadas del primer resultado', () async {
      final geocodificador = crearGeocodificador(
        MockClient((peticion) async {
          expect(peticion.url.path, '/search');
          expect(peticion.url.queryParameters['q'], contains('Tenerife'));
          return http.Response(
            json.encode([
              {'lat': '28.46', 'lon': '-16.25'},
            ]),
            200,
          );
        }),
      );

      final posicion = await geocodificador.buscarDireccion('Calle Castillo');

      expect(posicion, isNotNull);
      expect(posicion!.latitude, closeTo(28.46, 0.001));
      expect(posicion.longitude, closeTo(-16.25, 0.001));
    });

    test('devuelve null con resultados vacios', () async {
      final geocodificador = crearGeocodificador(
        MockClient((peticion) async => http.Response('[]', 200)),
      );

      expect(await geocodificador.buscarDireccion('inexistente'), isNull);
    });

    test('devuelve null con consulta vacia sin llamar a la red', () async {
      var peticiones = 0;
      final geocodificador = crearGeocodificador(
        MockClient((peticion) async {
          peticiones++;
          return http.Response('[]', 200);
        }),
      );

      expect(await geocodificador.buscarDireccion('   '), isNull);
      expect(peticiones, 0);
    });

    test('devuelve null ante un fallo de red', () async {
      final geocodificador = crearGeocodificador(
        MockClient((peticion) async => http.Response('error', 500)),
      );

      expect(await geocodificador.buscarDireccion('Calle Castillo'), isNull);
    });
  });
}
