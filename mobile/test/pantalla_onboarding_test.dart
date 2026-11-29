import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:tenerife_lifescore/features/onboarding/pantalla_onboarding.dart';

import 'utilidades_prueba.dart';

void main() {
  testWidgets('muestra la primera pagina de bienvenida', (tester) async {
    await tester.pumpWidget(
      MaterialApp(
        home: PantallaOnboarding(
          registroOnboarding: RegistroFalso(),
          dependencias: crearDependencias(),
        ),
      ),
    );

    expect(find.text('Bienvenido a Tenerife LifeScore'), findsOneWidget);
    expect(find.text('Saltar'), findsOneWidget);
    expect(find.text('Siguiente'), findsOneWidget);
  });

  testWidgets('avanza por todas las paginas hasta finalizar', (tester) async {
    final registro = RegistroFalso();
    await tester.pumpWidget(
      MaterialApp(
        home: PantallaOnboarding(
          registroOnboarding: registro,
          dependencias: crearDependencias(),
        ),
      ),
    );

    for (var pagina = 0; pagina < 4; pagina++) {
      await tester.tap(find.text('Siguiente'));
      await tester.pumpAndSettle();
    }

    expect(find.text('IA a tu servicio'), findsOneWidget);
    expect(find.text('Empezar'), findsOneWidget);

    await tester.tap(find.text('Empezar'));
    await tester.pumpAndSettle();

    expect(registro.visto, isTrue);
  });

  testWidgets('el boton saltar finaliza sin recorrer las paginas', (
    tester,
  ) async {
    final registro = RegistroFalso();
    await tester.pumpWidget(
      MaterialApp(
        home: PantallaOnboarding(
          registroOnboarding: registro,
          dependencias: crearDependencias(),
        ),
      ),
    );

    await tester.tap(find.text('Saltar'));
    await tester.pumpAndSettle();

    expect(registro.visto, isTrue);
  });
}
