import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:tenerife_lifescore/features/shared/tarjeta_resultado.dart';

void main() {
  Widget construirTarjeta({
    String? nombreZona = 'Centro (Santa Cruz)',
    double puntuacion = 6.5,
    String? resumenIa = 'Buena zona con servicios cerca.',
    bool cargandoIa = false,
  }) {
    return MaterialApp(
      home: Scaffold(
        body: TarjetaResultado(
          nombreZona: nombreZona,
          puntuacion: puntuacion,
          resumenIa: resumenIa,
          cargandoIa: cargandoIa,
          onAjustarPulsado: () {},
          onCerrarPulsado: () {},
        ),
      ),
    );
  }

  testWidgets('muestra zona puntuacion etiqueta y resumen', (tester) async {
    await tester.pumpWidget(construirTarjeta());

    expect(find.text('Centro (Santa Cruz)'), findsOneWidget);
    expect(find.text('6.5'), findsOneWidget);
    expect(find.text('Zona Media-Alta'), findsOneWidget);
    expect(find.text('Buena zona con servicios cerca.'), findsOneWidget);
  });

  testWidgets('muestra el indicador de carga de la ia', (tester) async {
    await tester.pumpWidget(construirTarjeta(cargandoIa: true));

    expect(find.byType(CircularProgressIndicator), findsOneWidget);
    expect(find.textContaining('analizando'), findsOneWidget);
  });

  testWidgets('muestra mensaje de reserva sin resumen', (tester) async {
    await tester.pumpWidget(construirTarjeta(resumenIa: null));

    expect(find.textContaining('asesor virtual'), findsOneWidget);
  });

  testWidgets('oculta el nombre de zona cuando no existe', (tester) async {
    await tester.pumpWidget(construirTarjeta(nombreZona: null));

    expect(find.byIcon(Icons.place), findsNothing);
  });

  testWidgets('invoca los callbacks de ajustar y cerrar', (tester) async {
    var ajustarPulsado = 0;
    var cerrarPulsado = 0;
    await tester.pumpWidget(
      MaterialApp(
        home: Scaffold(
          body: TarjetaResultado(
            puntuacion: 6.5,
            resumenIa: 'resumen',
            cargandoIa: false,
            onAjustarPulsado: () => ajustarPulsado++,
            onCerrarPulsado: () => cerrarPulsado++,
          ),
        ),
      ),
    );

    await tester.tap(find.byTooltip('Ajustar preferencias'));
    await tester.tap(find.byTooltip('Cerrar'));

    expect(ajustarPulsado, 1);
    expect(cerrarPulsado, 1);
  });
}
