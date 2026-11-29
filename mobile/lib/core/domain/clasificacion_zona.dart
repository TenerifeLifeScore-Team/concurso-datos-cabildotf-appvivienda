import 'package:material_ui/material_ui.dart';

import 'package:tenerife_lifescore/config/theme/app_colors.dart';

const double umbralZonaBaja = 1.5;
const double umbralZonaMedia = 4;
const double umbralZonaMediaAlta = 7;
const double umbralZonaAlta = 8.5;

class ClasificacionZona {
  const ClasificacionZona({required this.color, required this.etiqueta});

  final Color color;
  final String etiqueta;
}

ClasificacionZona clasificarZona(double puntuacion) {
  if (puntuacion <= umbralZonaBaja) {
    return const ClasificacionZona(
      color: AppColors.scoreCritical,
      etiqueta: 'Zona Baja',
    );
  }
  if (puntuacion <= umbralZonaMedia) {
    return const ClasificacionZona(
      color: AppColors.scoreLow,
      etiqueta: 'Zona Media',
    );
  }
  if (puntuacion <= umbralZonaMediaAlta) {
    return const ClasificacionZona(
      color: AppColors.scoreMedium,
      etiqueta: 'Zona Media-Alta',
    );
  }
  if (puntuacion <= umbralZonaAlta) {
    return const ClasificacionZona(
      color: AppColors.scoreHigh,
      etiqueta: 'Zona Alta',
    );
  }
  return const ClasificacionZona(
    color: AppColors.scoreTop,
    etiqueta: 'Zona Excelente',
  );
}
