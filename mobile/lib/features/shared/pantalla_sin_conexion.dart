import 'package:material_ui/material_ui.dart';

class PantallaSinConexion extends StatelessWidget {
  const PantallaSinConexion({super.key});

  @override
  Widget build(BuildContext context) {
    return Container(
      width: double.infinity,
      height: double.infinity,
      color: Colors.white,
      child: const Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          Icon(Icons.wifi_off_rounded, size: 100, color: Colors.grey),
          SizedBox(height: 24),
          Text(
            '¡Vaya! Sin conexión',
            style: TextStyle(
              fontSize: 28,
              fontWeight: FontWeight.bold,
              color: Colors.black87,
            ),
          ),
          SizedBox(height: 12),
          Padding(
            padding: EdgeInsets.symmetric(horizontal: 40),
            child: Text(
              'Tenerife LifeScore necesita internet para conectarse con '
              'nuestra IA y descargar los datos del mapa.\n\n'
              'Revisa tu conexión Wi-Fi o datos móviles para continuar '
              'descubriendo la isla.',
              textAlign: TextAlign.center,
              style: TextStyle(
                fontSize: 16,
                color: Colors.black54,
                height: 1.5,
              ),
            ),
          ),
        ],
      ),
    );
  }
}
