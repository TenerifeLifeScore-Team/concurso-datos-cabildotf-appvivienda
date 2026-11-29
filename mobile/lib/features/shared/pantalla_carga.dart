import 'dart:async';

import 'package:material_ui/material_ui.dart';

import 'package:tenerife_lifescore/config/parametros_app.dart';
import 'package:tenerife_lifescore/config/theme/app_colors.dart';

class PantallaCarga extends StatefulWidget {
  const PantallaCarga({super.key});

  @override
  State<PantallaCarga> createState() => _PantallaCargaState();
}

class _PantallaCargaState extends State<PantallaCarga> {
  bool _mostrarMensajeTardio = false;
  Timer? _temporizador;

  @override
  void initState() {
    super.initState();
    _temporizador = Timer(retardoMensajeCarga, () {
      if (mounted) {
        setState(() => _mostrarMensajeTardio = true);
      }
    });
  }

  @override
  void dispose() {
    _temporizador?.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Container(
        width: double.infinity,
        height: double.infinity,
        decoration: const BoxDecoration(
          gradient: LinearGradient(
            begin: Alignment.topLeft,
            end: Alignment.bottomRight,
            colors: [AppColors.terciary, AppColors.cuaternary],
          ),
        ),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Container(
              padding: const EdgeInsets.all(20),
              child: Image.asset(
                'assets/icons/icono_binario.png',
                width: 150,
                height: 150,
                fit: BoxFit.contain,
                color: Colors.white,
                errorBuilder: (context, error, stackTrace) => const Icon(
                  Icons.location_on,
                  size: 100,
                  color: Colors.white,
                ),
              ),
            ),
            const SizedBox(height: 10),
            const Text(
              'Tenerife LifeScore',
              style: TextStyle(
                color: Colors.white,
                fontSize: 28,
                fontWeight: FontWeight.bold,
                letterSpacing: 1.2,
              ),
            ),
            const SizedBox(height: 40),
            const CircularProgressIndicator(color: Colors.white),
            const SizedBox(height: 30),
            AnimatedOpacity(
              opacity: _mostrarMensajeTardio ? 1 : 0,
              duration: const Duration(milliseconds: 800),
              child: const Padding(
                padding: EdgeInsets.symmetric(horizontal: 40),
                child: Column(
                  children: [
                    Text(
                      'Despertando al servidor...',
                      style: TextStyle(
                        fontWeight: FontWeight.bold,
                        fontSize: 16,
                        color: Colors.white,
                      ),
                    ),
                    SizedBox(height: 8),
                    Text(
                      'Como usamos un servidor gratuito, el primer arranque '
                      'del día tarda un poquito. ¡Gracias por la paciencia! 🦦',
                      textAlign: TextAlign.center,
                      style: TextStyle(
                        color: Colors.white70,
                        fontSize: 14,
                        height: 1.4,
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
