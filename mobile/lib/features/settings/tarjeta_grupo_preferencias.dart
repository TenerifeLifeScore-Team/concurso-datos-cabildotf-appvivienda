import 'package:material_ui/material_ui.dart';

import 'package:tenerife_lifescore/config/theme/app_colors.dart';
import 'package:tenerife_lifescore/core/domain/estado_preferencias.dart';
import 'package:tenerife_lifescore/core/domain/item_configuracion.dart';

class TarjetaGrupoPreferencias extends StatelessWidget {
  const TarjetaGrupoPreferencias({
    super.key,
    required this.titulo,
    required this.valorSlider,
    required this.items,
    required this.preferencias,
    required this.onSliderCambiado,
    required this.onSliderFinalizado,
    required this.onCheckCambiado,
  });

  final String titulo;
  final double valorSlider;
  final List<ItemConfiguracion> items;
  final EstadoPreferencias preferencias;
  final ValueChanged<double> onSliderCambiado;
  final ValueChanged<double> onSliderFinalizado;
  final void Function(List<String> identificadores, bool valor) onCheckCambiado;

  @override
  Widget build(BuildContext context) {
    final todosDesmarcados = items.every(
      (item) =>
          item.identificadores.every((id) => preferencias.checks[id] == false),
    );

    return Card(
      margin: const EdgeInsets.symmetric(horizontal: 20, vertical: 8),
      elevation: 0,
      color: AppColors.surface,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(15),
        side: BorderSide(color: Colors.grey.shade200),
      ),
      child: ExpansionTile(
        shape: const RoundedRectangleBorder(
          side: BorderSide(color: Colors.transparent),
        ),
        collapsedShape: const RoundedRectangleBorder(
          side: BorderSide(color: Colors.transparent),
        ),
        tilePadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
        title: Row(
          mainAxisAlignment: MainAxisAlignment.spaceBetween,
          children: [
            Expanded(
              child: Text(
                titulo,
                style: const TextStyle(
                  fontWeight: FontWeight.bold,
                  fontSize: 16,
                ),
              ),
            ),
            const SizedBox(width: 8),
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
              decoration: BoxDecoration(
                color: AppColors.primary.withValues(alpha: 0.1),
                borderRadius: BorderRadius.circular(10),
              ),
              child: Text(
                valorSlider.toStringAsFixed(0),
                style: const TextStyle(
                  color: AppColors.primary,
                  fontWeight: FontWeight.bold,
                ),
              ),
            ),
          ],
        ),
        subtitle: Padding(
          padding: const EdgeInsets.only(top: 8),
          child: Slider(
            value: valorSlider,
            min: 0,
            max: 5,
            divisions: 5,
            activeColor: AppColors.primary,
            inactiveColor: AppColors.primary.withValues(alpha: 0.1),
            onChanged: onSliderCambiado,
            onChangeEnd: onSliderFinalizado,
          ),
        ),
        children: [
          Padding(
            padding: const EdgeInsets.only(left: 16, right: 8, bottom: 4),
            child: Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                const Text(
                  '(Personaliza tus opciones)',
                  style: TextStyle(
                    fontSize: 12,
                    color: Colors.grey,
                    fontStyle: FontStyle.italic,
                  ),
                ),
                TextButton(
                  style: TextButton.styleFrom(
                    padding: const EdgeInsets.symmetric(
                      horizontal: 8,
                      vertical: 0,
                    ),
                    minimumSize: Size.zero,
                    tapTargetSize: MaterialTapTargetSize.shrinkWrap,
                  ),
                  onPressed: () {
                    final todosLosIds = [
                      for (final item in items) ...item.identificadores,
                    ];
                    onCheckCambiado(todosLosIds, todosDesmarcados);
                  },
                  child: Text(
                    todosDesmarcados ? 'Marcar todo' : 'Desmarcar todo',
                    style: TextStyle(
                      fontSize: 12,
                      fontWeight: FontWeight.bold,
                      color: AppColors.primary.withValues(alpha: 0.8),
                    ),
                  ),
                ),
              ],
            ),
          ),
          ...items.map((item) {
            final marcado = item.identificadores.every(
              (id) => preferencias.checks[id] ?? false,
            );
            return CheckboxListTile(
              title: Text(item.etiqueta, style: const TextStyle(fontSize: 14)),
              value: marcado,
              dense: true,
              activeColor: AppColors.primary,
              controlAffinity: ListTileControlAffinity.leading,
              onChanged: (valor) {
                if (valor != null) {
                  onCheckCambiado(item.identificadores, valor);
                }
              },
            );
          }),
          const SizedBox(height: 10),
        ],
      ),
    );
  }
}
