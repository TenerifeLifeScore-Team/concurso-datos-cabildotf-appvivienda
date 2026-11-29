const String urlApiLifeScore = String.fromEnvironment(
  'LIFESCORE_API_URL',
  defaultValue: 'https://tenerife-lifescore-api.onrender.com',
);

const String claveCarto = String.fromEnvironment('CARTO_API_KEY');

const String plantillaCartoVoyager =
    'https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}{r}.png?key=$claveCarto';

const String agenteUsuarioNominatim = 'com.tenerifelifescore.app';

const Duration limiteExplicacionIa = Duration(seconds: 15);

const Duration retardoMensajeCarga = Duration(seconds: 5);

const double latitudCentroTenerife = 28.26;
const double longitudCentroTenerife = -16.523;
const double zoomInicialMapa = 9.4;

const double latitudMiZonaPorDefecto = 28.4636;
const double longitudMiZonaPorDefecto = -16.2518;
const double zoomMiZona = 13;
const double zoomPuntoAnalizado = 11.5;

const String pestanaConfiguracionPorDefecto = 'Servicios básicos';

const String colorHexagonoSinDatos = '#CCCCCC';

const String claveOnboardingVisto = 'ha_visto_onboarding';

const String mensajeErrorIa = 'No se pudo conectar con el asesor virtual.';
