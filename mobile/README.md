# Tenerife LifeScore (Flutter)

App Android/iOS con el mapa de calor de Tenerife, perfiles de usuario predefinidos y
análisis de zonas con asesoría de IA.

## Estructura

```text
lib/
├── main.dart                        # Punto de entrada y composición de dependencias
├── config/
│   ├── parametros_app.dart          # Constantes y claves vía --dart-define
│   ├── dependencias_aplicacion.dart # Raíz de composición (adaptadores concretos)
│   └── theme/
├── core/
│   ├── domain/    # Modelos y reglas puras (preferencias, clasificación, geometría)
│   ├── ports/     # RepositorioLifeScore, Geocodificador, ServicioUbicacion, …
│   └── adapters/  # HTTP, Nominatim, Geolocator, connectivity_plus, prefs, asset
└── features/
    ├── home/          # Pantalla principal con pestañas Explorar / Mi Zona
    ├── explore/       # Leyenda y menú de perfiles
    ├── my_zone/       # Barra de búsqueda y botón de análisis
    ├── settings/      # Panel de ajustes y tarjetas de grupo
    ├── onboarding/    # Intro de 5 páginas
    └── shared/        # Tarjeta de resultado, carga y pantalla sin conexión
```

Paquete Dart: `tenerife_lifescore`. Lints: `very_good_analysis`.
Flutter 3.50 deprecó `package:flutter/material.dart` en favor de
`package:material_ui/material_ui.dart`, que es el que se usa.

## Ejecución

```bash
flutter pub get
flutter run --dart-define=CARTO_API_KEY=<clave-carto>
```

La API key de CARTO y la URL de la API ya no están en el código:
`LIFESCORE_API_URL` (opcional, tiene valor por defecto) y `CARTO_API_KEY`
(obligatoria para ver las calles en "Mi Zona") se pasan por `--dart-define`.

La app necesita `assets/data/grid_tenerife.geojson`, que se descarga con
`python scripts/descargar_datos.py` desde la raíz del repositorio.

## Tests

```bash
flutter analyze
dart format --set-exit-if-changed .
flutter test --coverage
```

78 tests: dominio, adaptadores con HTTP simulado y widgets (incluida la pantalla
principal con puertos falsos). Cobertura actual ~90 %.
