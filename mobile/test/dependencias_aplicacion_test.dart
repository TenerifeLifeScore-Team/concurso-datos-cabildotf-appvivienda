import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:tenerife_lifescore/config/dependencias_aplicacion.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  test('crear dependencias instancia todos los adaptadores', () async {
    SharedPreferences.setMockInitialValues({});

    final dependencias = await DependenciasAplicacion.crear();

    expect(dependencias.repositorio, isNotNull);
    expect(dependencias.geocodificador, isNotNull);
    expect(dependencias.ubicacion, isNotNull);
    expect(dependencias.conectividad, isNotNull);
    expect(dependencias.cargadorGrid, isNotNull);
    expect(dependencias.registroOnboarding, isNotNull);
  });
}
