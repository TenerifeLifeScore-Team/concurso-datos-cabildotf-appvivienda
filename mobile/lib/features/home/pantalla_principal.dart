import 'dart:async';

import 'package:flutter_map/flutter_map.dart';
import 'package:latlong2/latlong.dart';
import 'package:material_ui/material_ui.dart';
import 'package:tenerife_lifescore/config/dependencias_aplicacion.dart';
import 'package:tenerife_lifescore/config/parametros_app.dart';
import 'package:tenerife_lifescore/config/theme/app_colors.dart';
import 'package:tenerife_lifescore/core/domain/arbol_configuracion.dart';
import 'package:tenerife_lifescore/core/domain/estado_preferencias.dart';
import 'package:tenerife_lifescore/core/domain/geometria_mapa.dart';
import 'package:tenerife_lifescore/core/domain/hexagono_mapa.dart';
import 'package:tenerife_lifescore/core/domain/perfil_usuario.dart';
import 'package:tenerife_lifescore/core/ports/servicio_ubicacion.dart';
import 'package:tenerife_lifescore/features/explore/leyenda_puntuacion.dart';
import 'package:tenerife_lifescore/features/explore/menu_perfiles.dart';
import 'package:tenerife_lifescore/features/my_zone/barra_busqueda.dart';
import 'package:tenerife_lifescore/features/my_zone/boton_analizar_aqui.dart';
import 'package:tenerife_lifescore/features/onboarding/pantalla_onboarding.dart';
import 'package:tenerife_lifescore/features/settings/panel_ajustes.dart';
import 'package:tenerife_lifescore/features/settings/panel_configuracion.dart';
import 'package:tenerife_lifescore/features/shared/pantalla_carga.dart';
import 'package:tenerife_lifescore/features/shared/pantalla_sin_conexion.dart';
import 'package:tenerife_lifescore/features/shared/tarjeta_resultado.dart';

const int pestanaExplorar = 0;
const int pestanaMiZona = 1;

const double bordeNormal = 0.5;
const double bordeSeleccionado = 3;

class PantallaPrincipal extends StatefulWidget {
  const PantallaPrincipal({super.key, required this.dependencias});

  final DependenciasAplicacion dependencias;

  @override
  State<PantallaPrincipal> createState() => _PantallaPrincipalState();
}

class _PantallaPrincipalState extends State<PantallaPrincipal> {
  final MapController _controladorMapa = MapController();
  final TextEditingController _controladorBusqueda = TextEditingController();

  bool _cargando = true;
  String? _mensajeError;
  bool _hayInternet = true;
  StreamSubscription<bool>? _suscripcionInternet;
  int _peticionActual = 0;

  ArbolConfiguracion? _arbolConfiguracion;
  EstadoPreferencias _preferencias = const EstadoPreferencias(
    sliders: {},
    checks: {},
  );
  String? _pestanaConfiguracion;
  Map<String, dynamic>? _gridHexagonal;

  List<HexagonoMapa> _hexagonos = const [];
  List<Polygon> _poligonosBase = const [];
  List<Polygon> _poligonosDibujados = const [];
  Map<String, double> _puntuaciones = {};
  int _indiceSeleccionado = -1;

  int _pestanaInferior = pestanaExplorar;
  bool _mostrarAjustes = false;
  bool _mostrarBotonAnalizar = true;
  bool _callesListas = false;
  LatLng? _ultimaPosicionMiZona;

  double? _puntuacionZona;
  String? _nombreZona;
  String? _resumenIa;
  bool _cargandoIa = false;

  @override
  void initState() {
    super.initState();
    _suscripcionInternet = widget.dependencias.conectividad.hayConexion.listen((
      conectado,
    ) {
      if (mounted) {
        setState(() => _hayInternet = conectado);
      }
    });
    _inicializar();
  }

  @override
  void dispose() {
    _suscripcionInternet?.cancel();
    _controladorBusqueda.dispose();
    super.dispose();
  }

  Future<void> _inicializar() async {
    try {
      final arbol = await widget.dependencias.repositorio
          .obtenerConfiguracion();
      final grid = await widget.dependencias.cargadorGrid.cargarGrid();
      final preferencias = construirEstadoInicial(arbol);
      setState(() {
        _arbolConfiguracion = arbol;
        _gridHexagonal = grid;
        _preferencias = preferencias;
        _pestanaConfiguracion =
            arbol.containsKey(pestanaConfiguracionPorDefecto)
            ? pestanaConfiguracionPorDefecto
            : arbol.keys.first;
      });
      await _actualizarMapa();
    } on Exception catch (error) {
      setState(() => _mensajeError = 'Error al iniciar: $error');
    } finally {
      setState(() => _cargando = false);
    }
  }

  Future<void> _actualizarMapa() async {
    final grid = _gridHexagonal;
    if (grid == null) {
      return;
    }
    try {
      final resultados = await widget.dependencias.repositorio
          .calcularPuntuaciones(_preferencias);
      final colores = <String, String>{
        for (final resultado in resultados)
          resultado.identificador: resultado.color,
      };
      final puntuaciones = <String, double>{
        for (final resultado in resultados)
          resultado.identificador: resultado.puntuacion,
      };
      final hexagonos = construirHexagonos(
        geojson: grid,
        coloresPorHexagono: colores,
      );
      setState(() {
        _hexagonos = hexagonos;
        _puntuaciones = puntuaciones;
        _poligonosBase = _construirPoligonos(hexagonos);
        _poligonosDibujados = List.of(_poligonosBase);
      });
    } on Exception catch (error) {
      debugPrint('Error actualizando mapa: $error');
    }
  }

  List<Polygon> _construirPoligonos(List<HexagonoMapa> hexagonos) {
    return [
      for (final hexagono in hexagonos)
        Polygon(
          points: hexagono.contorno,
          color: hexagono.color,
          borderStrokeWidth: bordeNormal,
          borderColor: Colors.white24,
          isFilled: true,
        ),
    ];
  }

  void _repintarBordes() {
    if (_poligonosBase.isEmpty) {
      return;
    }
    final repintados = <Polygon>[];
    Polygon? destacado;
    for (var indice = 0; indice < _poligonosBase.length; indice++) {
      final poligono = _poligonosBase[indice];
      final seleccionado = indice == _indiceSeleccionado;
      final nuevo = Polygon(
        points: poligono.points,
        color: poligono.color,
        borderStrokeWidth: seleccionado ? bordeSeleccionado : bordeNormal,
        borderColor: seleccionado ? Colors.black : Colors.white24,
        isFilled: true,
      );
      if (seleccionado) {
        destacado = nuevo;
      } else {
        repintados.add(nuevo);
      }
    }
    if (destacado != null) {
      repintados.add(destacado);
    }
    setState(() => _poligonosDibujados = repintados);
  }

  Future<void> _analizarHexagono(HexagonoMapa hexagono) async {
    _peticionActual++;
    final idPeticion = _peticionActual;

    final partes = hexagono.centroide.split(',');
    final latitud = double.parse(partes[0].trim());
    final longitud = double.parse(partes[1].trim());
    _controladorMapa.move(LatLng(latitud, longitud), zoomPuntoAnalizado);

    if (!mounted || _peticionActual != idPeticion) {
      return;
    }
    setState(() {
      _cargando = false;
      _puntuacionZona = _puntuaciones[hexagono.identificador] ?? 0;
      _resumenIa = null;
      _cargandoIa = true;
      _nombreZona = 'Buscando zona...';
    });

    final nombre = await widget.dependencias.geocodificador.nombreDeZona(
      latitud: latitud,
      longitud: longitud,
      municipioPreferido: hexagono.municipio,
    );
    if (!mounted || _peticionActual != idPeticion) {
      return;
    }
    setState(() => _nombreZona = nombre);

    await _cargarExplicacionIa(
      latitud: latitud,
      longitud: longitud,
      idPeticion: idPeticion,
    );
  }

  Future<void> _obtenerScoreDePunto(double latitud, double longitud) async {
    _peticionActual++;
    final idPeticion = _peticionActual;

    setState(() {
      _cargandoIa = false;
      _puntuacionZona = null;
      _resumenIa = null;
    });

    try {
      final resultado = await widget.dependencias.repositorio.analizarPunto(
        latitud: latitud,
        longitud: longitud,
        preferencias: _preferencias,
      );
      if (!mounted || _peticionActual != idPeticion) {
        return;
      }
      setState(() {
        _puntuacionZona = resultado.puntuacion;
        _cargandoIa = true;
      });
      await _cargarExplicacionIa(
        latitud: latitud,
        longitud: longitud,
        idPeticion: idPeticion,
      );
    } on Exception catch (error) {
      if (!mounted || _peticionActual != idPeticion) {
        return;
      }
      setState(() {
        _cargandoIa = false;
        _resumenIa = mensajeErrorIa;
      });
      debugPrint('Error analizando punto: $error');
    }
  }

  Future<void> _cargarExplicacionIa({
    required double latitud,
    required double longitud,
    required int idPeticion,
  }) async {
    try {
      final texto = await widget.dependencias.repositorio.explicarPunto(
        latitud: latitud,
        longitud: longitud,
        preferencias: _preferencias,
      );
      if (!mounted || _peticionActual != idPeticion) {
        return;
      }
      setState(() {
        _resumenIa = texto;
        _cargandoIa = false;
      });
    } on Exception {
      if (!mounted || _peticionActual != idPeticion) {
        return;
      }
      setState(() {
        _resumenIa = mensajeErrorIa;
        _cargandoIa = false;
      });
    }
  }

  Future<void> _irAMiUbicacion() async {
    final resultado = await widget.dependencias.ubicacion
        .obtenerPosicionActual();
    if (!mounted) {
      return;
    }
    if (resultado.estado == EstadoUbicacion.servicioDesactivado) {
      ScaffoldMessenger.of(
        context,
      ).showSnackBar(const SnackBar(content: Text('El GPS está desactivado')));
      return;
    }
    if (resultado.estado == EstadoUbicacion.permisoDenegado) {
      return;
    }
    final posicion = resultado.posicion;
    if (posicion == null) {
      return;
    }
    _controladorMapa.move(posicion, zoomMiZona);
    _limpiarAnalisis();
  }

  Future<void> _buscarDireccion(String consulta) async {
    if (consulta.isEmpty) {
      return;
    }
    _cerrarTarjeta();
    setState(() => _mostrarBotonAnalizar = false);
    final posicion = await widget.dependencias.geocodificador.buscarDireccion(
      consulta,
    );
    if (!mounted) {
      return;
    }
    if (posicion == null) {
      ScaffoldMessenger.of(
        context,
      ).showSnackBar(const SnackBar(content: Text('Dirección no encontrada')));
      return;
    }
    _controladorMapa.move(posicion, zoomMiZona);
    setState(() {
      _mostrarBotonAnalizar = true;
      _puntuacionZona = null;
      _resumenIa = null;
      _nombreZona = null;
    });
    FocusScope.of(context).unfocus();
  }

  Future<void> _analizarZonaActual() async {
    final centro = _controladorMapa.camera.center;
    setState(() {
      _mostrarBotonAnalizar = false;
      _nombreZona = 'Calculando...';
    });
    final nombre = await widget.dependencias.geocodificador.nombreDeZona(
      latitud: centro.latitude,
      longitud: centro.longitude,
    );
    if (!mounted) {
      return;
    }
    setState(() => _nombreZona = nombre);
    await _obtenerScoreDePunto(centro.latitude, centro.longitude);
  }

  void _limpiarAnalisis() {
    setState(() {
      _mostrarBotonAnalizar = true;
      _puntuacionZona = null;
      _resumenIa = null;
      _nombreZona = null;
    });
  }

  void _cerrarTarjeta() {
    _peticionActual++;
    setState(() {
      _indiceSeleccionado = -1;
      _puntuacionZona = null;
      _resumenIa = null;
      _nombreZona = null;
      _mostrarBotonAnalizar = true;
    });
    _repintarBordes();
  }

  void _aplicarPerfil(PerfilUsuario perfil) {
    setState(() => _preferencias = aplicarPerfil(perfil, _preferencias));
    _recalcularSegunPestana();
    _mostrarAviso('Cargando perfil: ${perfil.icono} ${perfil.nombre}...');
  }

  void _aplicarPerfilPorDefecto() {
    setState(() => _preferencias = restaurarPerfilPorDefecto(_preferencias));
    _recalcularSegunPestana();
    _mostrarAviso('Cargando perfil: 🌍 Por Defecto...');
  }

  void _mostrarAviso(String mensaje) {
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(
        content: Text(mensaje),
        backgroundColor: AppColors.primary,
        duration: const Duration(seconds: 2),
      ),
    );
  }

  void _recalcularSegunPestana() {
    if (_pestanaInferior == pestanaMiZona) {
      final centro = _controladorMapa.camera.center;
      _obtenerScoreDePunto(centro.latitude, centro.longitude);
    } else {
      _actualizarMapa();
    }
  }

  void _abrirMenuPerfiles() {
    mostrarMenuPerfiles(
      context,
      onPerfilSeleccionado: _aplicarPerfil,
      onPerfilPorDefecto: _aplicarPerfilPorDefecto,
    );
  }

  void _abrirPanelAjustes() {
    final arbol = _arbolConfiguracion;
    if (arbol == null) {
      return;
    }
    mostrarPanelAjustes(
      context: context,
      arbol: arbol,
      preferencias: _preferencias,
      pestanaSeleccionada: _pestanaConfiguracion,
      onPestanaCambiada: (pestana) =>
          setState(() => _pestanaConfiguracion = pestana),
      onSliderCambiado: (grupo, valor) =>
          setState(() => _preferencias = _preferencias.conSlider(grupo, valor)),
      onPreferenciasActualizadas: _recalcularSegunPestana,
      onCheckCambiado: (identificadores, valor) => setState(
        () => _preferencias = _preferencias.conChecks(identificadores, valor),
      ),
    );
  }

  void _tocarMapa(LatLng punto) {
    if (_pestanaInferior != pestanaExplorar) {
      _cerrarTarjeta();
      return;
    }
    final indice = indiceHexagonoTocado(punto, [
      for (final hexagono in _hexagonos) hexagono.contorno,
    ]);
    if (indice == -1) {
      _cerrarTarjeta();
      return;
    }
    setState(() => _indiceSeleccionado = indice);
    _repintarBordes();
    _analizarHexagono(_hexagonos[indice]);
  }

  void _cambiarPestanaInferior(int indice) {
    setState(() {
      _pestanaInferior = indice;
      _callesListas = false;
      _puntuacionZona = null;
      _resumenIa = null;
      _nombreZona = null;
      if (indice == pestanaMiZona) {
        _mostrarBotonAnalizar = true;
      }
    });
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (indice == pestanaExplorar) {
        _controladorMapa.move(
          const LatLng(latitudCentroTenerife, longitudCentroTenerife),
          zoomInicialMapa,
        );
      } else {
        final destino =
            _ultimaPosicionMiZona ??
            const LatLng(latitudMiZonaPorDefecto, longitudMiZonaPorDefecto);
        _controladorMapa.move(destino, zoomMiZona);
      }
      if (mounted) {
        setState(() => _callesListas = true);
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    if (_cargando) {
      return const Scaffold(body: PantallaCarga());
    }
    return Scaffold(
      resizeToAvoidBottomInset: false,
      body: Stack(
        children: [
          if (_pestanaInferior == pestanaExplorar)
            Positioned.fill(child: Container(color: AppColors.background)),
          Semantics(
            label:
                'Mapa interactivo de Tenerife. Mueve el mapa y pulsa en las '
                'zonas para ver su puntuación.',
            child: FlutterMap(
              mapController: _controladorMapa,
              options: MapOptions(
                initialCenter: const LatLng(
                  latitudCentroTenerife,
                  longitudCentroTenerife,
                ),
                initialZoom: zoomInicialMapa,
                onTap: (posicion, punto) => _tocarMapa(punto),
                onPositionChanged: (posicion, hayGesto) {
                  if (_pestanaInferior == pestanaMiZona) {
                    _ultimaPosicionMiZona = posicion.center;
                  }
                  if (hayGesto && !_mostrarBotonAnalizar && !_cargandoIa) {
                    _limpiarAnalisis();
                  }
                },
              ),
              children: [
                if (_pestanaInferior == pestanaMiZona && _callesListas)
                  TileLayer(
                    key: const ValueKey('capa_calle'),
                    urlTemplate: plantillaCartoVoyager,
                    subdomains: const ['a', 'b', 'c', 'd'],
                    userAgentPackageName: agenteUsuarioNominatim,
                    tileDisplay: const TileDisplay.instantaneous(),
                  ),
                if (_pestanaInferior == pestanaExplorar)
                  PolygonLayer(polygons: _poligonosDibujados),
              ],
            ),
          ),
          Positioned(
            top: 50,
            left: 15,
            right: 15,
            child: Row(
              children: [
                FloatingActionButton(
                  heroTag: 'btn_perfiles',
                  tooltip: 'Abrir menú de perfiles de usuario',
                  backgroundColor: Colors.white,
                  elevation: 4,
                  onPressed: () {
                    _cerrarTarjeta();
                    setState(() => _mostrarAjustes = false);
                    _abrirMenuPerfiles();
                  },
                  child: const Icon(
                    Icons.groups_3,
                    color: AppColors.primary,
                    size: 32,
                  ),
                ),
                const SizedBox(width: 10),
                Expanded(
                  child: AnimatedSwitcher(
                    duration: const Duration(milliseconds: 500),
                    child: _pestanaInferior == pestanaMiZona
                        ? BarraBusquedaZona(
                            key: const ValueKey('barra_busqueda'),
                            controlador: _controladorBusqueda,
                            onBuscar: _buscarDireccion,
                            onUbicacionActual: _irAMiUbicacion,
                          )
                        : const SizedBox.shrink(key: ValueKey('hueco_vacio')),
                  ),
                ),
                const SizedBox(width: 10),
                FloatingActionButton(
                  heroTag: 'btn_ajustes',
                  tooltip: _mostrarAjustes
                      ? 'Cerrar ajustes'
                      : 'Abrir ajustes de filtros',
                  backgroundColor: _mostrarAjustes
                      ? AppColors.primary
                      : Colors.white,
                  elevation: 4,
                  onPressed: () {
                    _cerrarTarjeta();
                    setState(() => _mostrarAjustes = !_mostrarAjustes);
                  },
                  child: Icon(
                    Icons.tune,
                    color: _mostrarAjustes ? Colors.white : AppColors.primary,
                    size: 30,
                  ),
                ),
              ],
            ),
          ),
          if (_pestanaInferior == pestanaMiZona) const MarcadorZonaCentral(),
          if (_pestanaInferior == pestanaMiZona &&
              _mostrarBotonAnalizar &&
              !_cargando)
            Positioned(
              bottom: 30,
              left: 80,
              right: 80,
              child: BotonAnalizarAqui(onAnalizar: _analizarZonaActual),
            ),
          if (_cargando)
            ColoredBox(
              color: Colors.white.withValues(alpha: 0.8),
              child: const Center(child: CircularProgressIndicator()),
            ),
          AnimatedPositioned(
            duration: const Duration(milliseconds: 400),
            curve: Curves.easeOutExpo,
            top: _mostrarAjustes ? 0 : MediaQuery.of(context).size.height,
            bottom: _mostrarAjustes ? 0 : -MediaQuery.of(context).size.height,
            left: 0,
            right: 0,
            child: DraggableScrollableSheet(
              initialChildSize: 0.4,
              minChildSize: 0.15,
              maxChildSize: 0.6,
              builder: (context, controladorScroll) {
                final arbol = _arbolConfiguracion;
                return Container(
                  decoration: const BoxDecoration(
                    color: AppColors.surface,
                    borderRadius: BorderRadius.vertical(
                      top: Radius.circular(24),
                    ),
                    boxShadow: [
                      BoxShadow(color: Colors.black26, blurRadius: 15),
                    ],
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
                        child: arbol == null
                            ? const SizedBox()
                            : PanelConfiguracion(
                                controladorScroll: controladorScroll,
                                arbol: arbol,
                                pestanaSeleccionada: _pestanaConfiguracion,
                                preferencias: _preferencias,
                                mensajeError: _mensajeError,
                                onPestanaCambiada: (pestana) => setState(
                                  () => _pestanaConfiguracion = pestana,
                                ),
                                onSliderCambiado: (grupo, valor) => setState(
                                  () => _preferencias = _preferencias.conSlider(
                                    grupo,
                                    valor,
                                  ),
                                ),
                                onPreferenciasActualizadas:
                                    _recalcularSegunPestana,
                                onCheckCambiado: (identificadores, valor) =>
                                    setState(
                                      () => _preferencias = _preferencias
                                          .conChecks(identificadores, valor),
                                    ),
                              ),
                      ),
                    ],
                  ),
                );
              },
            ),
          ),
          if (_pestanaInferior == pestanaExplorar && !_mostrarAjustes)
            const Positioned(
              bottom: 30,
              left: 15,
              right: 15,
              child: LeyendaPuntuacion(),
            ),
          Positioned(
            top: 110,
            right: 15,
            child: FloatingActionButton.small(
              heroTag: 'btn_info',
              tooltip: 'Ver instrucciones y ayuda',
              backgroundColor: Colors.white,
              elevation: 4,
              onPressed: () {
                Navigator.push(
                  context,
                  MaterialPageRoute<void>(
                    builder: (context) => PantallaOnboarding(
                      registroOnboarding:
                          widget.dependencias.registroOnboarding,
                      dependencias: widget.dependencias,
                    ),
                  ),
                );
              },
              child: const Icon(
                Icons.help_outline,
                color: AppColors.primary,
                size: 24,
              ),
            ),
          ),
          AnimatedSwitcher(
            duration: const Duration(milliseconds: 300),
            switchInCurve: Curves.easeOut,
            switchOutCurve: Curves.easeIn,
            child: _puntuacionZona != null
                ? TarjetaResultado(
                    key: const ValueKey('tarjeta_resultados'),
                    nombreZona: _nombreZona,
                    puntuacion: _puntuacionZona!,
                    resumenIa: _resumenIa,
                    cargandoIa: _cargandoIa,
                    onAjustarPulsado: _abrirPanelAjustes,
                    onCerrarPulsado: _cerrarTarjeta,
                  )
                : const SizedBox.shrink(key: ValueKey('tarjeta_vacia')),
          ),
          if (!_hayInternet) const PantallaSinConexion(),
        ],
      ),
      bottomNavigationBar: BottomNavigationBar(
        currentIndex: _pestanaInferior,
        selectedItemColor: AppColors.primary,
        onTap: _cambiarPestanaInferior,
        items: const [
          BottomNavigationBarItem(icon: Icon(Icons.map), label: 'Explorar'),
          BottomNavigationBarItem(
            icon: Icon(Icons.gps_fixed),
            label: 'Mi Zona',
          ),
        ],
      ),
    );
  }
}
