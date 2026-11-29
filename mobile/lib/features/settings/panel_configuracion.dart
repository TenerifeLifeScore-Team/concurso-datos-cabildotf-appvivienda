import 'package:material_ui/material_ui.dart';

import 'package:tenerife_lifescore/config/theme/app_colors.dart';
import 'package:tenerife_lifescore/core/domain/arbol_configuracion.dart';
import 'package:tenerife_lifescore/core/domain/estado_preferencias.dart';
import 'package:tenerife_lifescore/features/settings/tarjeta_grupo_preferencias.dart';

const List<String> ordenMacros = [
  'Servicios básicos',
  'Ocio y estilo de vida',
  'Restauración y socialización',
  'Consumo y vida diaria',
];

const int posicionDesconocida = 999;

class PanelConfiguracion extends StatelessWidget {
  const PanelConfiguracion({
    super.key,
    required this.controladorScroll,
    required this.arbol,
    required this.pestanaSeleccionada,
    required this.preferencias,
    required this.onPestanaCambiada,
    required this.onSliderCambiado,
    required this.onPreferenciasActualizadas,
    required this.onCheckCambiado,
    this.mensajeError,
    this.actualizarEstadoModal,
  });

  final ScrollController controladorScroll;
  final ArbolConfiguracion arbol;
  final String? pestanaSeleccionada;
  final EstadoPreferencias preferencias;
  final String? mensajeError;
  final StateSetter? actualizarEstadoModal;
  final ValueChanged<String> onPestanaCambiada;
  final void Function(String grupo, double valor) onSliderCambiado;
  final VoidCallback onPreferenciasActualizadas;
  final void Function(List<String> identificadores, bool valor) onCheckCambiado;

  @override
  Widget build(BuildContext context) {
    if (mensajeError != null) {
      return Center(child: Text(mensajeError!));
    }

    final macros = arbol.keys.toList()
      ..sort((a, b) {
        final posicionA = ordenMacros.indexOf(a);
        final posicionB = ordenMacros.indexOf(b);
        return (posicionA == posicionDesconocida
                ? posicionDesconocida
                : posicionA)
            .compareTo(
              posicionB == posicionDesconocida
                  ? posicionDesconocida
                  : posicionB,
            );
      });

    return ListView(
      controller: controladorScroll,
      padding: EdgeInsets.zero,
      children: [
        const Padding(
          padding: EdgeInsets.symmetric(horizontal: 20),
          child: Text(
            'Personaliza tu búsqueda',
            style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold),
          ),
        ),
        const SizedBox(height: 15),
        SingleChildScrollView(
          scrollDirection: Axis.horizontal,
          padding: const EdgeInsets.symmetric(horizontal: 20),
          child: Row(
            children: macros.map((macro) {
              final seleccionada = macro == pestanaSeleccionada;
              return Padding(
                padding: const EdgeInsets.only(right: 10),
                child: ChoiceChip(
                  label: Text(macro),
                  selected: seleccionada,
                  onSelected: (seleccionado) {
                    onPestanaCambiada(macro);
                    actualizarEstadoModal?.call(() {});
                  },
                  selectedColor: AppColors.primary,
                  labelStyle: TextStyle(
                    color: seleccionada ? Colors.white : Colors.black87,
                  ),
                  showCheckmark: false,
                ),
              );
            }).toList(),
          ),
        ),
        const Divider(height: 30, thickness: 1),
        if (pestanaSeleccionada != null)
          ..._construirListaGrupos(pestanaSeleccionada!),
        const SizedBox(height: 40),
      ],
    );
  }

  List<Widget> _construirListaGrupos(String macro) {
    final grupos = arbol[macro]!;
    final gruposOrdenados = grupos.keys.toList()..sort();

    return gruposOrdenados.map((grupo) {
      return TarjetaGrupoPreferencias(
        titulo: grupo,
        valorSlider: preferencias.sliders[grupo] ?? sliderPorDefecto,
        items: grupos[grupo]!,
        preferencias: preferencias,
        onSliderCambiado: (valor) {
          onSliderCambiado(grupo, valor);
          actualizarEstadoModal?.call(() {});
        },
        onSliderFinalizado: (_) => onPreferenciasActualizadas(),
        onCheckCambiado: (identificadores, valor) {
          onCheckCambiado(identificadores, valor);
          actualizarEstadoModal?.call(() {});
        },
      );
    }).toList();
  }
}
