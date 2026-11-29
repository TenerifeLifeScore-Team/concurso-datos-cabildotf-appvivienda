import 'package:shared_preferences/shared_preferences.dart';

import 'package:tenerife_lifescore/config/parametros_app.dart';
import 'package:tenerife_lifescore/core/ports/registro_onboarding.dart';

class RegistroOnboardingLocal implements RegistroOnboarding {
  RegistroOnboardingLocal({required SharedPreferences preferencias})
    : _preferencias = preferencias;

  final SharedPreferences _preferencias;

  @override
  Future<bool> onboardingVisto() async {
    return _preferencias.getBool(claveOnboardingVisto) ?? false;
  }

  @override
  Future<void> marcarOnboardingVisto() async {
    await _preferencias.setBool(claveOnboardingVisto, true);
  }
}
