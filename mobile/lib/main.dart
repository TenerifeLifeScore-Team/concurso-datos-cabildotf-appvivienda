import 'package:material_ui/material_ui.dart';

import 'package:tenerife_lifescore/config/dependencias_aplicacion.dart';
import 'package:tenerife_lifescore/config/theme/app_theme.dart';
import 'package:tenerife_lifescore/features/home/pantalla_principal.dart';
import 'package:tenerife_lifescore/features/onboarding/pantalla_onboarding.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  final dependencias = await DependenciasAplicacion.crear();
  final onboardingVisto = await dependencias.registroOnboarding
      .onboardingVisto();
  runApp(
    TenerifeLifeScoreApp(
      mostrarOnboarding: !onboardingVisto,
      dependencias: dependencias,
    ),
  );
}

class TenerifeLifeScoreApp extends StatelessWidget {
  const TenerifeLifeScoreApp({
    super.key,
    required this.mostrarOnboarding,
    required this.dependencias,
  });

  final bool mostrarOnboarding;
  final DependenciasAplicacion dependencias;

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Tenerife LifeScore',
      debugShowCheckedModeBanner: false,
      theme: AppTheme.light,
      home: mostrarOnboarding
          ? PantallaOnboarding(
              registroOnboarding: dependencias.registroOnboarding,
              dependencias: dependencias,
            )
          : PantallaPrincipal(dependencias: dependencias),
    );
  }
}
