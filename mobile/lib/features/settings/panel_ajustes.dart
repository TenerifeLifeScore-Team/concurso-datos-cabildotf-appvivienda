import 'package:material_ui/material_ui.dart';

import 'package:tenerife_lifescore/config/theme/app_colors.dart';
import 'package:tenerife_lifescore/core/domain/arbol_configuracion.dart';
import 'package:tenerife_lifescore/core/domain/estado_preferencias.dart';
import 'package:tenerife_lifescore/features/settings/panel_configuracion.dart';

Future<void> mostrarPanelAjustes({
  required BuildContext context,
  required ArbolConfiguracion arbol,
  required EstadoPreferencias preferencias,
  required String? pestanaSeleccionada,
  required void Function(String) onPestanaCambiada,
  required void Function(String grupo, double valor) onSliderCambiado,
  required VoidCallback onPreferenciasActualizadas,
  required void Function(List<String> identificadores, bool valor)
  onCheckCambiado,
}) {
  return showModalBottomSheet<void>(
    context: context,
    isScrollControlled: true,
    backgroundColor: Colors.transparent,
    builder: (context) {
      return StatefulBuilder(
        builder: (BuildContext context, StateSetter actualizarEstadoModal) {
          return DraggableScrollableSheet(
            initialChildSize: 0.6,
            minChildSize: 0.4,
            maxChildSize: 0.9,
            builder: (context, controladorScroll) {
              return Container(
                decoration: const BoxDecoration(
                  color: AppColors.surface,
                  borderRadius: BorderRadius.vertical(top: Radius.circular(24)),
                ),
                child: Column(
                  children: [
                    Center(
                      child: Container(
                        width: 40,
                        height: 5,
                        margin: const EdgeInsets.symmetric(vertical: 10),
                        decoration: BoxDecoration(
                          color: Colors.grey[300],
                          borderRadius: BorderRadius.circular(10),
                        ),
                      ),
                    ),
                    Expanded(
                      child: PanelConfiguracion(
                        controladorScroll: controladorScroll,
                        arbol: arbol,
                        pestanaSeleccionada: pestanaSeleccionada,
                        preferencias: preferencias,
                        actualizarEstadoModal: actualizarEstadoModal,
                        onPestanaCambiada: onPestanaCambiada,
                        onSliderCambiado: onSliderCambiado,
                        onPreferenciasActualizadas: onPreferenciasActualizadas,
                        onCheckCambiado: onCheckCambiado,
                      ),
                    ),
                  ],
                ),
              );
            },
          );
        },
      );
    },
  );
}
