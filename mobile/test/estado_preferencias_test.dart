import 'package:flutter_test/flutter_test.dart';
import 'package:tenerife_lifescore/core/domain/arbol_configuracion.dart';
import 'package:tenerife_lifescore/core/domain/estado_preferencias.dart';
import 'package:tenerife_lifescore/core/domain/item_configuracion.dart';
import 'package:tenerife_lifescore/core/domain/perfil_usuario.dart';

ArbolConfiguracion _arbolEjemplo() {
  return {
    'Servicios': {
      'Salud vital': [
        const ItemConfiguracion(
          etiqueta: 'Farmacias',
          identificadores: ['farmacia', 'farmacia_guardia'],
        ),
      ],
    },
    'Ocio': {
      'Bares': [
        const ItemConfiguracion(etiqueta: 'Bares', identificadores: ['bar']),
      ],
    },
  };
}

void main() {
  group('construirEstadoInicial', () {
    test('asigna el slider por defecto a cada grupo', () {
      final estado = construirEstadoInicial(_arbolEjemplo());

      expect(estado.sliders, {'Salud vital': 3, 'Bares': 3});
    });

    test('activa todas las actividades del arbol', () {
      final estado = construirEstadoInicial(_arbolEjemplo());

      expect(estado.checks, {
        'farmacia': true,
        'farmacia_guardia': true,
        'bar': true,
      });
    });
  });

  group('EstadoPreferencias.conSlider', () {
    test('actualiza solo el grupo indicado', () {
      final estado = construirEstadoInicial(_arbolEjemplo());

      final nuevo = estado.conSlider('Bares', 5);

      expect(nuevo.sliders['Bares'], 5);
      expect(nuevo.sliders['Salud vital'], 3);
    });
  });

  group('EstadoPreferencias.conChecks', () {
    test('propaga el valor a todos los identificadores', () {
      final estado = construirEstadoInicial(_arbolEjemplo());

      final nuevo = estado.conChecks(['farmacia', 'farmacia_guardia'], false);

      expect(nuevo.checks['farmacia'], isFalse);
      expect(nuevo.checks['farmacia_guardia'], isFalse);
      expect(nuevo.checks['bar'], isTrue);
    });
  });

  group('aplicarPerfil', () {
    test('solo modifica sliders que existen en el estado', () {
      final estado = construirEstadoInicial(_arbolEjemplo());
      const perfil = PerfilUsuario(
        nombre: 'Prueba',
        icono: 'X',
        sliders: {'Salud vital': 5, 'Grupo inexistente': 1},
        checksMarcados: [],
      );

      final nuevo = aplicarPerfil(perfil, estado);

      expect(nuevo.sliders['Salud vital'], 5);
      expect(nuevo.sliders.containsKey('Grupo inexistente'), isFalse);
    });

    test('desmarca todo antes de activar los checks del perfil', () {
      final estado = construirEstadoInicial(_arbolEjemplo());
      const perfil = PerfilUsuario(
        nombre: 'Prueba',
        icono: 'X',
        sliders: {},
        checksMarcados: ['bar'],
      );

      final nuevo = aplicarPerfil(perfil, estado);

      expect(nuevo.checks['bar'], isTrue);
      expect(nuevo.checks['farmacia'], isFalse);
      expect(nuevo.checks['farmacia_guardia'], isFalse);
    });

    test('ignora identificadores que no existen en el estado', () {
      final estado = construirEstadoInicial(_arbolEjemplo());
      const perfil = PerfilUsuario(
        nombre: 'Prueba',
        icono: 'X',
        sliders: {},
        checksMarcados: ['inexistente'],
      );

      final nuevo = aplicarPerfil(perfil, estado);

      expect(nuevo.checks.containsKey('inexistente'), isFalse);
    });
  });

  group('restaurarPerfilPorDefecto', () {
    test('vuelve a sliders a tres y todos los checks activos', () {
      final estado = construirEstadoInicial(_arbolEjemplo());
      final modificada = estado.conSlider('Bares', 1).conChecks(['bar'], false);

      final restaurada = restaurarPerfilPorDefecto(modificada);

      expect(restaurada.sliders, {'Salud vital': 3, 'Bares': 3});
      expect(restaurada.checks.values.every((valor) => valor), isTrue);
    });
  });

  group('perfilesPredefinidos', () {
    test('incluye los cuatro perfiles de la app', () {
      expect(
        perfilesPredefinidos.keys,
        containsAll([
          'Estudiante Universitario',
          'Fiestero',
          'Familia',
          'Jubilado',
        ]),
      );
    });

    test('cada perfil define nombre e icono coherentes', () {
      for (final entrada in perfilesPredefinidos.entries) {
        expect(entrada.value.nombre, entrada.key);
        expect(entrada.value.icono, isNotEmpty);
        expect(entrada.value.sliders, isNotEmpty);
        expect(entrada.value.checksMarcados, isNotEmpty);
      }
    });
  });
}
