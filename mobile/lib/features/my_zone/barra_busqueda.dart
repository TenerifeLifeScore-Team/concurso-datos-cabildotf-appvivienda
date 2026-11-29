import 'package:material_ui/material_ui.dart';

import 'package:tenerife_lifescore/config/theme/app_colors.dart';

class BarraBusquedaZona extends StatelessWidget {
  const BarraBusquedaZona({
    super.key,
    required this.controlador,
    required this.onBuscar,
    required this.onUbicacionActual,
  });

  final TextEditingController controlador;
  final ValueChanged<String> onBuscar;
  final VoidCallback onUbicacionActual;

  @override
  Widget build(BuildContext context) {
    return Card(
      color: Colors.white,
      surfaceTintColor: Colors.transparent,
      elevation: 4,
      margin: EdgeInsets.zero,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(30)),
      child: Padding(
        padding: const EdgeInsets.symmetric(horizontal: 15, vertical: 4),
        child: Row(
          children: [
            const Icon(Icons.search, color: Colors.grey),
            const SizedBox(width: 10),
            Expanded(
              child: TextField(
                controller: controlador,
                decoration: const InputDecoration(
                  hintText: 'Buscar zona...',
                  border: InputBorder.none,
                  isDense: true,
                ),
                textInputAction: TextInputAction.search,
                onSubmitted: onBuscar,
              ),
            ),
            Container(width: 1, height: 24, color: Colors.grey[300]),
            IconButton(
              icon: const Icon(Icons.my_location, color: AppColors.primary),
              onPressed: onUbicacionActual,
              tooltip: 'Ir a mi ubicación',
              padding: EdgeInsets.zero,
              constraints: const BoxConstraints(),
            ),
          ],
        ),
      ),
    );
  }
}
