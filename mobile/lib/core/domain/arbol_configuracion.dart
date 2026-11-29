import 'package:tenerife_lifescore/core/domain/item_configuracion.dart';

typedef ArbolConfiguracion = Map<String, Map<String, List<ItemConfiguracion>>>;

ArbolConfiguracion parsearArbolConfiguracion(Map<String, dynamic> json) {
  final arbol = <String, Map<String, List<ItemConfiguracion>>>{};
  json.forEach((macro, gruposJson) {
    final grupos = <String, List<ItemConfiguracion>>{};
    (gruposJson as Map<String, dynamic>).forEach((grupo, itemsJson) {
      grupos[grupo] = (itemsJson as List)
          .map(
            (item) => ItemConfiguracion.desdeJson(item as Map<String, dynamic>),
          )
          .toList();
    });
    arbol[macro] = grupos;
  });
  return arbol;
}
