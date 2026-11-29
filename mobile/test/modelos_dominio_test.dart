import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:tenerife_lifescore/core/domain/arbol_configuracion.dart';
import 'package:tenerife_lifescore/core/domain/hexagono_mapa.dart';
import 'package:tenerife_lifescore/core/domain/resultados.dart';

void main() {
  group('parsearArbolConfiguracion', () {
    test('construye la jerarquia completa desde el json', () {
      final arbol = parsearArbolConfiguracion({
        'Servicios': {
          'Salud vital': [
            {
              'label': 'Farmacias',
              'ids': ['farmacia'],
            },
          ],
        },
      });

      final items = arbol['Servicios']!['Salud vital']!;
      expect(items, hasLength(1));
      expect(items.first.etiqueta, 'Farmacias');
      expect(items.first.identificadores, ['farmacia']);
    });
  });

  group('ResultadoHexagono.desdeJson', () {
    test('lee identificador puntuacion y color', () {
      final resultado = ResultadoHexagono.desdeJson({
        'hex_id': 'HEX_0001',
        'score_final': 7.25,
        'color': '#32c850',
      });

      expect(resultado.identificador, 'HEX_0001');
      expect(resultado.puntuacion, 7.25);
      expect(resultado.color, '#32c850');
    });
  });

  group('ResultadoPunto.desdeJson', () {
    test('lee la puntuacion y el conteo efectivo', () {
      final resultado = ResultadoPunto.desdeJson({
        'score': 6.5,
        'detalles': {'farmacia': 1.2, 'bar': 0.5},
      });

      expect(resultado.puntuacion, 6.5);
      expect(resultado.conteoEfectivo, {'farmacia': 1.2, 'bar': 0.5});
    });

    test('tolera la ausencia de detalles', () {
      final resultado = ResultadoPunto.desdeJson({'score': 0});

      expect(resultado.puntuacion, 0);
      expect(resultado.conteoEfectivo, isEmpty);
    });
  });

  group('construirHexagonos', () {
    final geojson = <String, dynamic>{
      'features': [
        {
          'properties': {
            'hex_id': 'HEX_0001',
            'municipio': 'Santa Cruz',
            'centroide': '28.3, -16.5',
          },
          'geometry': {
            'type': 'Polygon',
            'coordinates': [
              [
                [-16.5, 28.3],
                [-16.4, 28.3],
                [-16.4, 28.4],
              ],
            ],
          },
        },
      ],
    };

    test('parsea contorno color y propiedades', () {
      final hexagonos = construirHexagonos(
        geojson: geojson,
        coloresPorHexagono: {'HEX_0001': '#ff3c3c'},
      );

      expect(hexagonos, hasLength(1));
      final hexagono = hexagonos.first;
      expect(hexagono.identificador, 'HEX_0001');
      expect(hexagono.municipio, 'Santa Cruz');
      expect(hexagono.contorno, hasLength(3));
      expect(hexagono.contorno.first.latitude, 28.3);
      expect(hexagono.contorno.first.longitude, -16.5);
      expect(hexagono.color, const Color(0xFFFF3C3C));
    });

    test('usa el color por defecto cuando falta el resultado', () {
      final hexagonos = construirHexagonos(
        geojson: geojson,
        coloresPorHexagono: const {},
      );

      expect(hexagonos.first.color, const Color(0xFFCCCCCC));
    });
  });

  group('mapaDeColores y mapaDePuntuaciones', () {
    final resultados = [
      {'hex_id': 'h1', 'score_final': 3.5, 'color': '#ff0000'},
      {'hex_id': 'h2', 'score_final': 8.0, 'color': '#00ff00'},
    ];

    test('indexa color y puntuacion por hexagono', () {
      expect(mapaDeColores(resultados), {'h1': '#ff0000', 'h2': '#00ff00'});
      expect(mapaDePuntuaciones(resultados), {'h1': 3.5, 'h2': 8.0});
    });

    test('descarta puntuaciones nulas', () {
      final conNulos = [
        {'hex_id': 'h1', 'color': '#ff0000'},
      ];

      expect(mapaDePuntuaciones(conNulos), isEmpty);
    });
  });
}
