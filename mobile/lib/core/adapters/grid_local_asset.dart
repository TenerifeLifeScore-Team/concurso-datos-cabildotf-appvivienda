import 'dart:convert';

import 'package:flutter/services.dart' show rootBundle;

import 'package:tenerife_lifescore/core/ports/cargador_grid.dart';

const String rutaGridHexagonal = 'assets/data/grid_tenerife.geojson';

class GridLocalAsset implements CargadorGrid {
  @override
  Future<Map<String, dynamic>> cargarGrid() async {
    final texto = await rootBundle.loadString(rutaGridHexagonal);
    return json.decode(texto) as Map<String, dynamic>;
  }
}
