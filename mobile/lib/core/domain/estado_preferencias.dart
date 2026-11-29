import 'package:tenerife_lifescore/core/domain/arbol_configuracion.dart';
import 'package:tenerife_lifescore/core/domain/perfil_usuario.dart';

const double sliderPorDefecto = 3;

class EstadoPreferencias {
  const EstadoPreferencias({required this.sliders, required this.checks});

  final Map<String, double> sliders;
  final Map<String, bool> checks;

  EstadoPreferencias conSlider(String grupo, double valor) {
    final nuevosSliders = Map<String, double>.from(sliders);
    nuevosSliders[grupo] = valor;
    return EstadoPreferencias(sliders: nuevosSliders, checks: checks);
  }

  EstadoPreferencias conChecks(List<String> identificadores, bool valor) {
    final nuevosChecks = Map<String, bool>.from(checks);
    for (final identificador in identificadores) {
      nuevosChecks[identificador] = valor;
    }
    return EstadoPreferencias(sliders: sliders, checks: nuevosChecks);
  }
}

EstadoPreferencias construirEstadoInicial(ArbolConfiguracion arbol) {
  final sliders = <String, double>{};
  final checks = <String, bool>{};
  for (final grupos in arbol.values) {
    for (final grupo in grupos.keys) {
      sliders[grupo] = sliderPorDefecto;
    }
    for (final items in grupos.values) {
      for (final item in items) {
        for (final identificador in item.identificadores) {
          checks[identificador] = true;
        }
      }
    }
  }
  return EstadoPreferencias(sliders: sliders, checks: checks);
}

EstadoPreferencias aplicarPerfil(
  PerfilUsuario perfil,
  EstadoPreferencias actual,
) {
  final sliders = Map<String, double>.from(actual.sliders);
  perfil.sliders.forEach((grupo, valor) {
    if (sliders.containsKey(grupo)) {
      sliders[grupo] = valor;
    }
  });

  final checks = <String, bool>{
    for (final identificador in actual.checks.keys) identificador: false,
  };
  for (final identificador in perfil.checksMarcados) {
    if (checks.containsKey(identificador)) {
      checks[identificador] = true;
    }
  }

  return EstadoPreferencias(sliders: sliders, checks: checks);
}

EstadoPreferencias restaurarPerfilPorDefecto(EstadoPreferencias actual) {
  return EstadoPreferencias(
    sliders: {for (final grupo in actual.sliders.keys) grupo: sliderPorDefecto},
    checks: {
      for (final identificador in actual.checks.keys) identificador: true,
    },
  );
}
