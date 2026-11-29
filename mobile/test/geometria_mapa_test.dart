import 'package:flutter_test/flutter_test.dart';
import 'package:latlong2/latlong.dart';
import 'package:tenerife_lifescore/core/domain/geometria_mapa.dart';

void main() {
  const cuadrado = [LatLng(0, 0), LatLng(0, 10), LatLng(10, 10), LatLng(10, 0)];

  group('puntoDentroDePoligono', () {
    test('detecta un punto interior', () {
      expect(puntoDentroDePoligono(const LatLng(5, 5), cuadrado), isTrue);
    });

    test('descarta un punto exterior', () {
      expect(puntoDentroDePoligono(const LatLng(20, 20), cuadrado), isFalse);
    });

    test('descarta un punto en el eje opuesto', () {
      expect(puntoDentroDePoligono(const LatLng(-1, -1), cuadrado), isFalse);
    });

    test('detecta un punto muy cerca del borde interior', () {
      expect(puntoDentroDePoligono(const LatLng(0.001, 5), cuadrado), isTrue);
    });
  });

  group('indiceHexagonoTocado', () {
    const segundoCuadrado = [
      LatLng(0, 20),
      LatLng(0, 30),
      LatLng(10, 30),
      LatLng(10, 20),
    ];

    test('devuelve el indice del contorno tocado', () {
      final indice = indiceHexagonoTocado(const LatLng(5, 25), [
        cuadrado,
        segundoCuadrado,
      ]);

      expect(indice, 1);
    });

    test('devuelve menos uno cuando no se toca ninguno', () {
      final indice = indiceHexagonoTocado(const LatLng(50, 50), [
        cuadrado,
        segundoCuadrado,
      ]);

      expect(indice, -1);
    });
  });
}
