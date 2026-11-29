import 'package:material_ui/material_ui.dart';

import 'package:tenerife_lifescore/config/theme/app_colors.dart';

const List<double> paradasLeyenda = [0, 0.15, 0.4, 0.7, 1];

class LeyendaPuntuacion extends StatelessWidget {
  const LeyendaPuntuacion({super.key});

  @override
  Widget build(BuildContext context) {
    return Semantics(
      label:
          'Puntuación LifeScore. Leyenda de puntuación: de 0 a 10. El 0 es '
          'rojo, indicando la puntuación más baja, y el 10 es azul, '
          'indicando la puntuación máxima.',
      child: IgnorePointer(
        child: Container(
          padding: const EdgeInsets.symmetric(horizontal: 15, vertical: 12),
          decoration: BoxDecoration(
            color: Colors.white.withValues(alpha: 0.95),
            borderRadius: BorderRadius.circular(20),
            boxShadow: const [
              BoxShadow(
                color: Colors.black12,
                blurRadius: 10,
                offset: Offset(0, 4),
              ),
            ],
          ),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              Text(
                'Puntuación LifeScore',
                style: TextStyle(
                  fontSize: 12,
                  fontWeight: FontWeight.bold,
                  color: Colors.grey[800],
                ),
              ),
              const SizedBox(height: 8),
              Container(
                height: 12,
                decoration: BoxDecoration(
                  borderRadius: BorderRadius.circular(10),
                  gradient: const LinearGradient(
                    colors: [
                      AppColors.scoreCritical,
                      AppColors.scoreLow,
                      AppColors.scoreMedium,
                      AppColors.scoreHigh,
                      AppColors.scoreTop,
                    ],
                    stops: paradasLeyenda,
                  ),
                ),
              ),
              const SizedBox(height: 6),
              const SizedBox(
                height: 16,
                child: Stack(
                  children: [
                    Align(
                      alignment: Alignment.centerLeft,
                      child: Text(
                        '0',
                        style: TextStyle(
                          fontSize: 11,
                          fontWeight: FontWeight.bold,
                        ),
                      ),
                    ),
                    Align(
                      alignment: Alignment(-0.6, 0),
                      child: Text(
                        '2',
                        style: TextStyle(fontSize: 10, color: Colors.grey),
                      ),
                    ),
                    Align(
                      alignment: Alignment(-0.2, 0),
                      child: Text(
                        '4',
                        style: TextStyle(fontSize: 10, color: Colors.grey),
                      ),
                    ),
                    Align(
                      alignment: Alignment(0.2, 0),
                      child: Text(
                        '6',
                        style: TextStyle(fontSize: 10, color: Colors.grey),
                      ),
                    ),
                    Align(
                      alignment: Alignment(0.6, 0),
                      child: Text(
                        '8',
                        style: TextStyle(fontSize: 10, color: Colors.grey),
                      ),
                    ),
                    Align(
                      alignment: Alignment.centerRight,
                      child: Text(
                        '10',
                        style: TextStyle(
                          fontSize: 11,
                          fontWeight: FontWeight.bold,
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
