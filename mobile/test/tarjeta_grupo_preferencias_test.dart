import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:tenerife_lifescore/core/domain/estado_preferencias.dart';
import 'package:tenerife_lifescore/core/domain/item_configuracion.dart';
import 'package:tenerife_lifescore/features/settings/tarjeta_grupo_preferencias.dart';

void main() {
  const items = [
    ItemConfiguracion(
      etiqueta: 'Farmacias',
      identificadores: ['farmacia', 'farmacia_guardia'],
    ),
    ItemConfiguracion(etiqueta: 'Bares', identificadores: ['bar']),
  ];

  Widget construirTarjeta({
    required EstadoPreferencias preferencias,
    required void Function(List<String> identificadores, bool valor)
    onCheckCambiado,
    ValueChanged<double>? onSliderCambiado,
    ValueChanged<double>? onSliderFinalizado,
  }) {
    return MaterialApp(
      home: Scaffold(
        body: TarjetaGrupoPreferencias(
          titulo: 'Salud vital',
          valorSlider: 4,
          items: items,
          preferencias: preferencias,
          onSliderCambiado: onSliderCambiado ?? (_) {},
          onSliderFinalizado: onSliderFinalizado ?? (_) {},
          onCheckCambiado: onCheckCambiado,
        ),
      ),
    );
  }

  testWidgets('muestra titulo y valor actual del slider', (tester) async {
    await tester.pumpWidget(
      construirTarjeta(
        preferencias: const EstadoPreferencias(sliders: {}, checks: {}),
        onCheckCambiado: (_, __) {},
      ),
    );

    expect(find.text('Salud vital'), findsOneWidget);
    expect(find.text('4'), findsOneWidget);
  });

  testWidgets('refleja el estado de los checks', (tester) async {
    await tester.pumpWidget(
      construirTarjeta(
        preferencias: const EstadoPreferencias(
          sliders: {},
          checks: {'farmacia': true, 'farmacia_guardia': true, 'bar': false},
        ),
        onCheckCambiado: (_, __) {},
      ),
    );
    await tester.tap(find.text('Salud vital'));
    await tester.pumpAndSettle();

    expect(
      tester
          .widget<CheckboxListTile>(
            find.widgetWithText(CheckboxListTile, 'Farmacias'),
          )
          .value,
      isTrue,
    );
    expect(
      tester
          .widget<CheckboxListTile>(
            find.widgetWithText(CheckboxListTile, 'Bares'),
          )
          .value,
      isFalse,
    );
  });

  testWidgets('propaga el cambio de un check individual', (tester) async {
    List<String>? recibidos;
    bool? valorRecibido;
    await tester.pumpWidget(
      construirTarjeta(
        preferencias: const EstadoPreferencias(sliders: {}, checks: {}),
        onCheckCambiado: (identificadores, valor) {
          recibidos = identificadores;
          valorRecibido = valor;
        },
      ),
    );
    await tester.tap(find.text('Salud vital'));
    await tester.pumpAndSettle();
    await tester.tap(find.widgetWithText(CheckboxListTile, 'Bares'));

    expect(recibidos, ['bar']);
    expect(valorRecibido, isTrue);
  });

  testWidgets('marca o desmarca el grupo completo', (tester) async {
    List<String>? recibidos;
    bool? valorRecibido;
    await tester.pumpWidget(
      construirTarjeta(
        preferencias: const EstadoPreferencias(
          sliders: {},
          checks: {'farmacia': false, 'farmacia_guardia': false, 'bar': false},
        ),
        onCheckCambiado: (identificadores, valor) {
          recibidos = identificadores;
          valorRecibido = valor;
        },
      ),
    );
    await tester.tap(find.text('Salud vital'));
    await tester.pumpAndSettle();
    await tester.tap(find.text('Marcar todo'));

    expect(recibidos, ['farmacia', 'farmacia_guardia', 'bar']);
    expect(valorRecibido, isTrue);
  });

  testWidgets('notifica cuando termina el movimiento del slider', (
    tester,
  ) async {
    var finalizado = 0;
    await tester.pumpWidget(
      construirTarjeta(
        preferencias: const EstadoPreferencias(sliders: {}, checks: {}),
        onCheckCambiado: (_, __) {},
        onSliderFinalizado: (_) => finalizado++,
      ),
    );
    await tester.tap(find.text('Salud vital'));
    await tester.pumpAndSettle();
    final slider = find.byType(Slider);
    await tester.drag(slider, const Offset(40, 0));
    await tester.pumpAndSettle();

    expect(finalizado, greaterThan(0));
  });
}
