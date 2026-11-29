import 'package:material_ui/material_ui.dart';

import 'package:tenerife_lifescore/config/theme/app_colors.dart';
import 'package:tenerife_lifescore/core/domain/clasificacion_zona.dart';

class TarjetaResultado extends StatelessWidget {
  const TarjetaResultado({
    required this.puntuacion,
    required this.resumenIa,
    required this.cargandoIa,
    required this.onAjustarPulsado,
    required this.onCerrarPulsado,
    super.key,
    this.nombreZona,
    this.alineacion = Alignment.bottomCenter,
  });

  final String? nombreZona;
  final double puntuacion;
  final String? resumenIa;
  final bool cargandoIa;
  final VoidCallback onAjustarPulsado;
  final Alignment alineacion;
  final VoidCallback onCerrarPulsado;

  @override
  Widget build(BuildContext context) {
    final clasificacion = clasificarZona(puntuacion);

    return Align(
      alignment: alineacion,
      child: Container(
        margin: EdgeInsets.only(
          left: 20,
          right: 20,
          top: alineacion == Alignment.topCenter ? 25 : 20,
          bottom: 20,
        ),
        padding: const EdgeInsets.fromLTRB(20, 15, 20, 20),
        decoration: BoxDecoration(
          color: Colors.white,
          borderRadius: BorderRadius.circular(24),
          boxShadow: [
            BoxShadow(
              color: Colors.black.withValues(alpha: 0.15),
              blurRadius: 20,
              offset: const Offset(0, 10),
            ),
          ],
        ),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            if (nombreZona != null && nombreZona!.isNotEmpty)
              Padding(
                padding: const EdgeInsets.only(bottom: 15, left: 5),
                child: Row(
                  children: [
                    const Icon(Icons.place, size: 18, color: Colors.grey),
                    const SizedBox(width: 8),
                    Expanded(
                      child: Text(
                        nombreZona!,
                        style: const TextStyle(
                          fontSize: 15,
                          fontWeight: FontWeight.w600,
                          color: Colors.black87,
                        ),
                        maxLines: 1,
                        overflow: TextOverflow.ellipsis,
                      ),
                    ),
                  ],
                ),
              ),
            Row(
              children: [
                Container(
                  width: 60,
                  height: 60,
                  decoration: BoxDecoration(
                    color: clasificacion.color.withValues(alpha: 0.1),
                    shape: BoxShape.circle,
                    border: Border.all(color: clasificacion.color, width: 2),
                  ),
                  child: Center(
                    child: Text(
                      puntuacion.toStringAsFixed(1),
                      style: TextStyle(
                        fontSize: 22,
                        fontWeight: FontWeight.bold,
                        color: clasificacion.color,
                      ),
                    ),
                  ),
                ),
                const SizedBox(width: 15),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      const Text(
                        'LifeScore',
                        style: TextStyle(
                          fontSize: 14,
                          color: Colors.grey,
                          fontWeight: FontWeight.w500,
                        ),
                      ),
                      Text(
                        clasificacion.etiqueta,
                        style: const TextStyle(
                          fontSize: 18,
                          fontWeight: FontWeight.bold,
                        ),
                      ),
                    ],
                  ),
                ),
                Row(
                  children: [
                    IconButton(
                      icon: const Icon(Icons.tune_rounded, color: Colors.grey),
                      onPressed: onAjustarPulsado,
                      tooltip: 'Ajustar preferencias',
                    ),
                    IconButton(
                      icon: const Icon(
                        Icons.close_rounded,
                        color: Colors.black87,
                      ),
                      onPressed: onCerrarPulsado,
                      tooltip: 'Cerrar',
                    ),
                  ],
                ),
              ],
            ),
            const SizedBox(height: 20),
            Container(
              padding: const EdgeInsets.all(16),
              decoration: BoxDecoration(
                color: const Color(0xFFF0F4FF),
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: const Color(0xFFD6E4FF)),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Row(
                    children: [
                      Icon(
                        Icons.auto_awesome,
                        size: 16,
                        color: AppColors.primary,
                      ),
                      SizedBox(width: 8),
                      Text(
                        'Análisis Inteligente',
                        style: TextStyle(
                          fontSize: 12,
                          fontWeight: FontWeight.bold,
                          color: AppColors.primary,
                          letterSpacing: 0.5,
                        ),
                      ),
                    ],
                  ),
                  const SizedBox(height: 10),
                  if (cargandoIa)
                    const Row(
                      children: [
                        SizedBox(
                          width: 15,
                          height: 15,
                          child: CircularProgressIndicator(strokeWidth: 2),
                        ),
                        SizedBox(width: 10),
                        Text(
                          'Consultando datos y analizando...',
                          style: TextStyle(
                            color: Colors.grey,
                            fontSize: 13,
                            fontStyle: FontStyle.italic,
                          ),
                        ),
                      ],
                    )
                  else
                    Text(
                      resumenIa ?? 'No se pudo conectar con el asesor virtual.',
                      style: const TextStyle(
                        fontSize: 14,
                        color: Colors.black87,
                        height: 1.4,
                      ),
                    ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}
