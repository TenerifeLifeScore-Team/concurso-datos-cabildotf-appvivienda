import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:tenerife_lifescore/features/shared/pantalla_carga.dart';

void main() {
  testWidgets('muestra la pantalla de carga con el titulo', (tester) async {
    await tester.pumpWidget(
      const MaterialApp(home: Scaffold(body: PantallaCarga())),
    );

    expect(find.text('Tenerife LifeScore'), findsOneWidget);
    expect(find.byType(CircularProgressIndicator), findsOneWidget);

    await tester.pump(const Duration(seconds: 6));
    await tester.pump(const Duration(milliseconds: 900));

    expect(find.textContaining('Despertando al servidor'), findsOneWidget);
  });
}
