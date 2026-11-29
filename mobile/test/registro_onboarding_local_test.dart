import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:tenerife_lifescore/core/adapters/registro_onboarding_local.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  group('RegistroOnboardingLocal', () {
    test('devuelve false cuando la clave no existe', () async {
      SharedPreferences.setMockInitialValues({});
      final registro = RegistroOnboardingLocal(
        preferencias: await SharedPreferences.getInstance(),
      );

      expect(await registro.onboardingVisto(), isFalse);
    });

    test('recuerda que el onboarding ya se vio', () async {
      SharedPreferences.setMockInitialValues({'ha_visto_onboarding': true});
      final registro = RegistroOnboardingLocal(
        preferencias: await SharedPreferences.getInstance(),
      );

      expect(await registro.onboardingVisto(), isTrue);
    });

    test('marca el onboarding como visto', () async {
      SharedPreferences.setMockInitialValues({});
      final registro = RegistroOnboardingLocal(
        preferencias: await SharedPreferences.getInstance(),
      );

      await registro.marcarOnboardingVisto();

      expect(await registro.onboardingVisto(), isTrue);
    });
  });
}
