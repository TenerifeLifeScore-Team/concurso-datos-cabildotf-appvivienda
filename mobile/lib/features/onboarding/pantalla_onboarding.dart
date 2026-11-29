import 'package:material_ui/material_ui.dart';

import 'package:tenerife_lifescore/config/dependencias_aplicacion.dart';
import 'package:tenerife_lifescore/config/theme/app_colors.dart';
import 'package:tenerife_lifescore/core/ports/registro_onboarding.dart';
import 'package:tenerife_lifescore/features/home/pantalla_principal.dart';

class PantallaOnboarding extends StatefulWidget {
  const PantallaOnboarding({
    super.key,
    required this.registroOnboarding,
    required this.dependencias,
  });

  final RegistroOnboarding registroOnboarding;
  final DependenciasAplicacion dependencias;

  @override
  State<PantallaOnboarding> createState() => _PantallaOnboardingState();
}

class _PaginaOnboarding {
  const _PaginaOnboarding({
    required this.titulo,
    required this.texto,
    this.imagen,
    this.icono,
  });

  final String titulo;
  final String texto;
  final String? imagen;
  final IconData? icono;
}

const List<_PaginaOnboarding> _paginas = [
  _PaginaOnboarding(
    titulo: 'Bienvenido a Tenerife LifeScore',
    texto:
        'Descubre tu zona ideal para vivir en Tenerife. Nuestra app evalúa '
        'cada rincón de la isla basándose en lo que realmente te importa '
        'para encontrar tu lugar perfecto.',
    imagen: 'assets/icons/icono_binario.png',
  ),
  _PaginaOnboarding(
    titulo: 'Explorar vs Mi Zona',
    texto:
        "Usa la pestaña 'Explorar' para ver el mapa de calor interactivo de "
        "toda la isla. Cambia a 'Mi Zona' si prefieres buscar una dirección "
        'concreta y analizar todo su entorno.',
    icono: Icons.map_rounded,
  ),
  _PaginaOnboarding(
    titulo: 'Perfiles Rápidos',
    texto:
        '¿Eres estudiante, vienes en familia o buscas salir de fiesta? '
        'Toca el icono de perfil arriba a la izquierda para cargar al '
        'instante los filtros ideales para tu estilo de vida.',
    icono: Icons.people_alt_rounded,
  ),
  _PaginaOnboarding(
    titulo: 'Ajusta a tu Medida',
    texto:
        'Abre el menú de ajustes para usar los sliders y darle más '
        'importancia a los servicios que quieras. ¡Abre las tarjetas para '
        'afinar marcando o desmarcando servicios específicos!',
    icono: Icons.tune_rounded,
  ),
  _PaginaOnboarding(
    titulo: 'IA a tu servicio',
    texto:
        'Toca cualquier hexágono en el mapa o analiza una ubicación en '
        '"Mi Zona" y nuestro asesor virtual analizará cientos de datos al '
        'instante para darte un resumen detallado de los pros y contras '
        'de esa zona.',
    icono: Icons.auto_awesome_rounded,
  ),
];

class _PantallaOnboardingState extends State<PantallaOnboarding> {
  final PageController _controladorPaginas = PageController();
  int _paginaActual = 0;

  Future<void> _finalizar() async {
    await widget.registroOnboarding.marcarOnboardingVisto();
    if (!mounted) {
      return;
    }
    if (Navigator.canPop(context)) {
      Navigator.pop(context);
    } else {
      Navigator.pushReplacement(
        context,
        MaterialPageRoute<void>(
          builder: (context) =>
              PantallaPrincipal(dependencias: widget.dependencias),
        ),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    final ultimaPagina = _paginaActual == _paginas.length - 1;
    return Scaffold(
      backgroundColor: Colors.white,
      body: SafeArea(
        child: Column(
          children: [
            Align(
              alignment: Alignment.topRight,
              child: TextButton(
                onPressed: _finalizar,
                child: const Text(
                  'Saltar',
                  style: TextStyle(color: Colors.grey, fontSize: 16),
                ),
              ),
            ),
            Expanded(
              child: PageView.builder(
                controller: _controladorPaginas,
                onPageChanged: (index) => setState(() => _paginaActual = index),
                itemCount: _paginas.length,
                itemBuilder: (context, index) {
                  final pagina = _paginas[index];
                  return Padding(
                    padding: const EdgeInsets.symmetric(horizontal: 40),
                    child: Column(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        if (pagina.imagen != null)
                          Image.asset(
                            pagina.imagen!,
                            height: 130,
                            color: AppColors.primary,
                          ),
                        if (pagina.icono != null)
                          Icon(
                            pagina.icono,
                            size: 120,
                            color: AppColors.primary,
                          ),
                        const SizedBox(height: 40),
                        Text(
                          pagina.titulo,
                          textAlign: TextAlign.center,
                          style: const TextStyle(
                            fontSize: 24,
                            fontWeight: FontWeight.bold,
                          ),
                        ),
                        const SizedBox(height: 20),
                        Text(
                          pagina.texto,
                          textAlign: TextAlign.center,
                          style: TextStyle(
                            fontSize: 16,
                            color: Colors.grey[600],
                            height: 1.5,
                          ),
                        ),
                      ],
                    ),
                  );
                },
              ),
            ),
            Padding(
              padding: const EdgeInsets.all(30),
              child: Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Row(
                    children: List.generate(
                      _paginas.length,
                      (index) => Container(
                        margin: const EdgeInsets.only(right: 8),
                        height: 10,
                        width: _paginaActual == index ? 25 : 10,
                        decoration: BoxDecoration(
                          color: _paginaActual == index
                              ? AppColors.primary
                              : Colors.grey[300],
                          borderRadius: BorderRadius.circular(5),
                        ),
                      ),
                    ),
                  ),
                  ElevatedButton(
                    style: ElevatedButton.styleFrom(
                      backgroundColor: AppColors.primary,
                      foregroundColor: Colors.white,
                      shape: RoundedRectangleBorder(
                        borderRadius: BorderRadius.circular(30),
                      ),
                      padding: const EdgeInsets.symmetric(
                        horizontal: 24,
                        vertical: 12,
                      ),
                    ),
                    onPressed: () {
                      if (ultimaPagina) {
                        _finalizar();
                      } else {
                        _controladorPaginas.nextPage(
                          duration: const Duration(milliseconds: 300),
                          curve: Curves.easeInOut,
                        );
                      }
                    },
                    child: Text(ultimaPagina ? 'Empezar' : 'Siguiente'),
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
