class ResultadoHexagono {
  const ResultadoHexagono({
    required this.identificador,
    required this.puntuacion,
    required this.color,
  });

  factory ResultadoHexagono.desdeJson(Map<String, dynamic> json) {
    return ResultadoHexagono(
      identificador: json['hex_id'] as String,
      puntuacion: (json['score_final'] as num).toDouble(),
      color: json['color'] as String,
    );
  }

  final String identificador;
  final double puntuacion;
  final String color;
}

class ResultadoPunto {
  const ResultadoPunto({
    required this.puntuacion,
    required this.conteoEfectivo,
  });

  factory ResultadoPunto.desdeJson(Map<String, dynamic> json) {
    final detalles = <String, double>{};
    ((json['detalles'] as Map<String, dynamic>?) ?? <String, dynamic>{})
        .forEach((actividad, valor) {
          detalles[actividad] = (valor as num).toDouble();
        });
    return ResultadoPunto(
      puntuacion: (json['score'] as num).toDouble(),
      conteoEfectivo: detalles,
    );
  }

  final double puntuacion;
  final Map<String, double> conteoEfectivo;
}
