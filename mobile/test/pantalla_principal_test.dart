import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:tenerife_lifescore/config/dependencias_aplicacion.dart';
import 'package:tenerife_lifescore/features/home/pantalla_principal.dart';

import 'utilidades_prueba.dart';

Future<void> pumpPantalla(
  WidgetTester tester,
  DependenciasAplicacion dependencias,
) async {
  await tester.pumpWidget(
    MaterialApp(home: PantallaPrincipal(dependencias: dependencias)),
  );
  await tester.pump();
  await tester.pump(const Duration(milliseconds: 600));
}

Future<void> abrirTarjetaDeResultado(WidgetTester tester) async {
  await tester.tapAt(const Offset(200, 400));
  await tester.pump();
  await tester.pump(const Duration(milliseconds: 700));
}

void main() {
  testWidgets('carga la configuracion y pinta la leyenda', (tester) async {
    final repositorio = RepositorioFalso();

    await pumpPantalla(tester, crearDependencias(repositorio: repositorio));

    expect(find.byType(BottomNavigationBar), findsOneWidget);
    expect(find.text('Puntuación LifeScore'), findsOneWidget);
    expect(repositorio.peticionesMapa, 1);
  });

  testWidgets('al tocar el hexagono muestra el resultado con la ia', (
    tester,
  ) async {
    final repositorio = RepositorioFalso();
    await pumpPantalla(tester, crearDependencias(repositorio: repositorio));

    await abrirTarjetaDeResultado(tester);

    expect(find.byKey(const ValueKey('tarjeta_resultados')), findsOneWidget);
    expect(find.text('Zona de prueba (Arona)'), findsOneWidget);
    expect(find.text('Resumen de prueba de la zona.'), findsOneWidget);
    expect(repositorio.peticionesExplicacion, 1);
  });

  testWidgets('al cerrar la tarjeta desaparece el resultado', (tester) async {
    await pumpPantalla(tester, crearDependencias());

    await abrirTarjetaDeResultado(tester);
    await tester.tap(find.byTooltip('Cerrar'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 400));

    expect(find.byKey(const ValueKey('tarjeta_resultados')), findsNothing);
  });

  testWidgets('desde la tarjeta se abre el panel de ajustes', (tester) async {
    await pumpPantalla(tester, crearDependencias());
    await abrirTarjetaDeResultado(tester);

    final antes = find.text('Personaliza tu búsqueda').evaluate().length;
    await tester.tap(find.byTooltip('Ajustar preferencias'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 500));
    final despues = find.text('Personaliza tu búsqueda').evaluate().length;

    expect(despues, greaterThan(antes));
  });

  testWidgets('cambia a la pestana Mi Zona y muestra la barra de busqueda', (
    tester,
  ) async {
    await pumpPantalla(tester, crearDependencias());

    await tester.tap(find.text('Mi Zona'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 600));

    expect(find.byType(TextField), findsOneWidget);
    expect(find.text('ANALIZAR AQUÍ'), findsOneWidget);
  });

  testWidgets('buscar una direccion actualiza el mapa', (tester) async {
    final geocodificador = GeocodificadorFalso();
    await pumpPantalla(
      tester,
      crearDependencias(geocodificador: geocodificador),
    );
    await tester.tap(find.text('Mi Zona'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 600));

    await tester.enterText(find.byType(TextField), 'Calle Castillo');
    await tester.testTextInput.receiveAction(TextInputAction.search);
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 600));

    expect(geocodificador.busquedas, 1);
  });

  testWidgets('el boton analizar aqui analiza el centro del mapa', (
    tester,
  ) async {
    final repositorio = RepositorioFalso();
    await pumpPantalla(tester, crearDependencias(repositorio: repositorio));
    await tester.tap(find.text('Mi Zona'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 600));

    await tester.tap(find.text('ANALIZAR AQUÍ'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 700));

    expect(repositorio.peticionesPunto, 1);
    expect(find.text('Zona de prueba (Arona)'), findsOneWidget);
    expect(find.text('6.5'), findsOneWidget);
  });

  testWidgets('el boton de ubicacion mueve el mapa sin errores', (
    tester,
  ) async {
    await pumpPantalla(tester, crearDependencias());
    await tester.tap(find.text('Mi Zona'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 600));

    await tester.tap(find.byTooltip('Ir a mi ubicación'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 400));

    expect(tester.takeException(), isNull);
  });

  testWidgets('aplicar un perfil recalcula el mapa', (tester) async {
    final repositorio = RepositorioFalso();
    await pumpPantalla(tester, crearDependencias(repositorio: repositorio));

    await tester.tap(find.byTooltip('Abrir menú de perfiles de usuario'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 500));
    expect(find.text('Elige tu perfil'), findsOneWidget);

    await tester.tap(find.text('Estudiante Universitario'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 600));

    expect(repositorio.peticionesMapa, greaterThan(1));
  });

  testWidgets('el panel de ajustes recalcula al mover un slider', (
    tester,
  ) async {
    final repositorio = RepositorioFalso();
    await pumpPantalla(tester, crearDependencias(repositorio: repositorio));

    await tester.tap(find.byTooltip('Abrir ajustes de filtros'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 500));
    expect(find.text('Personaliza tu búsqueda'), findsOneWidget);

    final slider = find.byType(Slider).first;
    await tester.ensureVisible(slider);
    await tester.pump(const Duration(milliseconds: 500));
    await tester.drag(slider, const Offset(60, 0));
    await tester.pumpAndSettle();

    expect(repositorio.peticionesMapa, greaterThan(1));
  });

  testWidgets('muestra la pantalla de sin conexion sin red', (tester) async {
    await pumpPantalla(
      tester,
      crearDependencias(conectividad: ConectividadFalsa(conectada: false)),
    );

    expect(find.text('¡Vaya! Sin conexión'), findsOneWidget);
  });
}
