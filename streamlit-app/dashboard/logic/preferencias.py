from collections.abc import Mapping

from lifescore_core.domain.models.preferencias_usuario import PreferenciasUsuario

JerarquiaConfiguracion = dict[str, dict[str, list[dict]]]


def construir_preferencias(
    jerarquia: JerarquiaConfiguracion,
    sliders: Mapping[str, float],
    estados_checks: Mapping[tuple[str, str], bool],
) -> PreferenciasUsuario:
    checks: dict[str, bool] = {}
    for grupos in jerarquia.values():
        for grupo, items in grupos.items():
            for item in items:
                estado = estados_checks.get((grupo, item["label"]), True)
                for clave in item["ids"]:
                    checks[clave] = estado
    return PreferenciasUsuario(sliders=dict(sliders), checks=checks)
