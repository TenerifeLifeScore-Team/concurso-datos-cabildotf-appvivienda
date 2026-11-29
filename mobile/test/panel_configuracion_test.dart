import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:tenerife_lifescore/core/domain/estado_preferencias.dart';
import 'package:tenerife_lifescore/core/domain/item_configuracion.dart';
import 'package:tenerife_lifescore/features/settings/panel_configuracion.dart';

void main() {
  const arbol = <String, Map<String, List<ItemConfiguracion>>>{
    'Servicios básicos': {
      'Salud vital': [
        ItemConfiguracion(etiqueta: 'Farmacias', identificadores: ['farmacia']),
      ],
    },
    'Ocio y estilo de vida': {
      'Cultura': [
        ItemConfiguracion(etiqueta: 'Museos', identificadores: ['museo']),
      ],
    },
  };

  Widget construirPanel({
    required ValueChanged<String> onPestanaCambiada,
    String? pestana = 'Servicios básicos',
  }) {
    return MaterialApp(
      home: Scaffold(
        body: PanelConfiguracion(
          controladorScroll: ScrollController(),
          arbol: arbol,
          pestanaSeleccionada: pestana,
          preferencias: const EstadoPreferencias(sliders: {}, checks: {}),
          onPestanaCambiada: onPestanaCambiada,
          onSliderCambiado: (_, __) {},
          onPreferenciasActualizadas: () {},
          onCheckCambiado: (_, __) {},
        ),
      ),
    );
  }

  testWidgets('muestra el titulo y las pestanas en el orden establecido', (
    tester,
  ) async {
    await tester.pumpWidget(construirPanel(onPestanaCambiada: (_) {}));

    expect(find.text('Personaliza tu búsqueda'), findsOneWidget);
    final chips = tester
        .widgetList<ChoiceChip>(find.byType(ChoiceChip))
        .map((chip) => chip.label as Text)
        .map((texto) => texto.data)
        .toList();
    expect(chips, ['Servicios básicos', 'Ocio y estilo de vida']);
  });

  testWidgets('muestra los grupos de la pestana seleccionada', (tester) async {
    await tester.pumpWidget(construirPanel(onPestanaCambiada: (_) {}));

    expect(find.text('Salud vital'), findsOneWidget);
    expect(find.text('Cultura'), findsNothing);
  });

  testWidgets('notifica el cambio de pestana', (tester) async {
    String? pestanaNotificada;
    await tester.pumpWidget(
      construirPanel(
        onPestanaCambiada: (pestana) => pestanaNotificada = pestana,
      ),
    );

    await tester.tap(find.text('Ocio y estilo de vida'));

    expect(pestanaNotificada, 'Ocio y estilo de vida');
  });

  testWidgets('muestra el mensaje de error cuando existe', (tester) async {
    await tester.pumpWidget(
      MaterialApp(
        home: Scaffold(
          body: PanelConfiguracion(
            controladorScroll: ScrollController(),
            arbol: arbol,
            pestanaSeleccionada: null,
            preferencias: const EstadoPreferencias(sliders: {}, checks: {}),
            mensajeError: 'Sin conexión con el servidor',
            onPestanaCambiada: (_) {},
            onSliderCambiado: (_, __) {},
            onPreferenciasActualizadas: () {},
            onCheckCambiado: (_, __) {},
          ),
        ),
      ),
    );

    expect(find.text('Sin conexión con el servidor'), findsOneWidget);
  });
}
