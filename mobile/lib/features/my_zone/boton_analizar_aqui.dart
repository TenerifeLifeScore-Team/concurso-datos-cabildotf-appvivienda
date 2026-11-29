import 'package:material_ui/material_ui.dart';

import 'package:tenerife_lifescore/config/theme/app_colors.dart';

class BotonAnalizarAqui extends StatelessWidget {
  const BotonAnalizarAqui({super.key, required this.onAnalizar});

  final VoidCallback onAnalizar;

  @override
  Widget build(BuildContext context) {
    return ElevatedButton.icon(
      onPressed: onAnalizar,
      icon: const Icon(Icons.analytics_outlined, color: Colors.white),
      label: const Text(
        'ANALIZAR AQUÍ',
        style: TextStyle(
          color: Colors.white,
          fontWeight: FontWeight.bold,
          fontSize: 16,
        ),
      ),
      style: ElevatedButton.styleFrom(
        backgroundColor: AppColors.primary,
        foregroundColor: Colors.white,
        padding: const EdgeInsets.symmetric(vertical: 16),
        elevation: 4,
        shadowColor: AppColors.primary.withValues(alpha: 0.5),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(30)),
      ),
    );
  }
}

class MarcadorZonaCentral extends StatelessWidget {
  const MarcadorZonaCentral({super.key});

  @override
  Widget build(BuildContext context) {
    return const IgnorePointer(
      child: Center(
        child: Padding(
          padding: EdgeInsets.only(bottom: 40),
          child: Icon(Icons.location_on, color: Colors.red, size: 50),
        ),
      ),
    );
  }
}
