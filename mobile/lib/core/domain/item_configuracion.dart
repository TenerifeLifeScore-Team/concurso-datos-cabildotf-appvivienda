class ItemConfiguracion {
  const ItemConfiguracion({
    required this.etiqueta,
    required this.identificadores,
  });

  factory ItemConfiguracion.desdeJson(Map<String, dynamic> json) {
    return ItemConfiguracion(
      etiqueta: json['label'] as String,
      identificadores: List<String>.from(json['ids'] as List),
    );
  }

  final String etiqueta;
  final List<String> identificadores;
}
