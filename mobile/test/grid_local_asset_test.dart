import 'package:flutter_test/flutter_test.dart';
import 'package:tenerife_lifescore/core/adapters/grid_local_asset.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  group('GridLocalAsset', () {
    test('carga el grid hexagonal empaquetado', () async {
      final grid = await GridLocalAsset().cargarGrid();

      expect(grid['features'], isA<List<dynamic>>());
      expect((grid['features'] as List).length, greaterThan(1000));
      final primera = (grid['features'] as List).first as Map<String, dynamic>;
      expect(
        (primera['properties'] as Map<String, dynamic>)['hex_id'],
        startsWith('HEX_'),
      );
    });
  });
}
