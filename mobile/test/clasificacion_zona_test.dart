import 'package:flutter_test/flutter_test.dart';
import 'package:tenerife_lifescore/config/theme/app_colors.dart';
import 'package:tenerife_lifescore/core/domain/clasificacion_zona.dart';

void main() {
  group('clasificarZona', () {
    test('clasifica la puntuacion minima como zona baja', () {
      final clasificacion = clasificarZona(0);

      expect(clasificacion.etiqueta, 'Zona Baja');
      expect(clasificacion.color, AppColors.scoreCritical);
    });

    test('incluye el umbral de zona baja', () {
      expect(clasificarZona(1.5).etiqueta, 'Zona Baja');
    });

    test('clasifica justo por encima del umbral como zona media', () {
      expect(clasificarZona(1.6).etiqueta, 'Zona Media');
      expect(clasificarZona(4).etiqueta, 'Zona Media');
    });

    test('clasifica el tramo medio-alto', () {
      expect(clasificarZona(4.1).etiqueta, 'Zona Media-Alta');
      expect(clasificarZona(7).etiqueta, 'Zona Media-Alta');
    });

    test('clasifica el tramo alto hasta su umbral', () {
      expect(clasificarZona(7.1).etiqueta, 'Zona Alta');
      expect(clasificarZona(8.5).etiqueta, 'Zona Alta');
    });

    test('clasifica por encima de ocho coma cinco como excelente', () {
      final clasificacion = clasificarZona(8.6);

      expect(clasificacion.etiqueta, 'Zona Excelente');
      expect(clasificacion.color, AppColors.scoreTop);
    });
  });
}
