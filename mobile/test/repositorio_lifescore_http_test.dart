import 'dart:convert';

import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:tenerife_lifescore/core/adapters/repositorio_lifescore_http.dart';
import 'package:tenerife_lifescore/core/domain/estado_preferencias.dart';

void main() {
  const preferencias = EstadoPreferencias(
    sliders: {'Salud vital': 4},
    checks: {'farmacia': true},
  );

  RepositorioLifeScoreHttp crearRepositorio(MockClient cliente) {
    return RepositorioLifeScoreHttp(
      cliente: cliente,
      urlBase: 'https://api.test',
    );
  }

  group('obtenerConfiguracion', () {
    test('descarga y parsea el arbol de configuracion', () async {
      final repositorio = crearRepositorio(
        MockClient((peticion) async {
          expect(peticion.url.toString(), 'https://api.test/config');
          return http.Response(
            json.encode({
              'Servicios': {
                'Salud vital': [
                  {
                    'label': 'Farmacias',
                    'ids': ['farmacia'],
                  },
                ],
              },
            }),
            200,
          );
        }),
      );

      final arbol = await repositorio.obtenerConfiguracion();

      expect(arbol['Servicios']!['Salud vital']!.first.etiqueta, 'Farmacias');
    });

    test('lanza error cuando el servidor falla', () async {
      final repositorio = crearRepositorio(
        MockClient((peticion) async => http.Response('error', 500)),
      );

      expect(repositorio.obtenerConfiguracion(), throwsA(isA<Exception>()));
    });
  });

  group('calcularPuntuaciones', () {
    test('envia preferencias y parsea los resultados', () async {
      final repositorio = crearRepositorio(
        MockClient((peticion) async {
          expect(peticion.url.toString(), 'https://api.test/calculate');
          final cuerpo = json.decode(peticion.body) as Map<String, dynamic>;
          expect(cuerpo['sliders'], {'Salud vital': 4});
          expect(cuerpo['checks'], {'farmacia': true});
          return http.Response(
            json.encode([
              {'hex_id': 'h1', 'score_final': 5.5, 'color': '#ff0000'},
            ]),
            200,
          );
        }),
      );

      final resultados = await repositorio.calcularPuntuaciones(preferencias);

      expect(resultados, hasLength(1));
      expect(resultados.first.identificador, 'h1');
      expect(resultados.first.puntuacion, 5.5);
    });
  });

  group('analizarPunto', () {
    test('envia coordenadas y parsea el resultado', () async {
      final repositorio = crearRepositorio(
        MockClient((peticion) async {
          expect(peticion.url.toString(), 'https://api.test/calculate-point');
          final cuerpo = json.decode(peticion.body) as Map<String, dynamic>;
          expect(cuerpo['lat'], 28.3);
          expect(cuerpo['lon'], -16.5);
          return http.Response(
            json.encode({
              'score': 6.25,
              'detalles': {'farmacia': 1.2},
            }),
            200,
          );
        }),
      );

      final resultado = await repositorio.analizarPunto(
        latitud: 28.3,
        longitud: -16.5,
        preferencias: preferencias,
      );

      expect(resultado.puntuacion, 6.25);
      expect(resultado.conteoEfectivo['farmacia'], 1.2);
    });
  });

  group('explicarPunto', () {
    test('devuelve el resumen de la ia', () async {
      final repositorio = crearRepositorio(
        MockClient((peticion) async {
          expect(peticion.url.toString(), 'https://api.test/explain-point');
          return http.Response(
            json.encode({'resumen_ia': 'Zona con encanto.'}),
            200,
          );
        }),
      );

      final resumen = await repositorio.explicarPunto(
        latitud: 28.3,
        longitud: -16.5,
        preferencias: preferencias,
      );

      expect(resumen, 'Zona con encanto.');
    });

    test('devuelve el mensaje de error cuando el servidor falla', () async {
      final repositorio = crearRepositorio(
        MockClient((peticion) async => http.Response('error', 503)),
      );

      final resumen = await repositorio.explicarPunto(
        latitud: 28.3,
        longitud: -16.5,
        preferencias: preferencias,
      );

      expect(resumen, contains('asesor virtual'));
    });
  });
}
