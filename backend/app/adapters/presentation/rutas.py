from typing import Annotated

from fastapi import APIRouter, Depends, Request

from backend.app.contexto import ContextoAplicacion
from backend.app.esquemas_api import (
    PeticionPreferencias,
    PeticionPunto,
    RespuestaPunto,
    RespuestaPuntuacionHexagono,
    RespuestaResumen,
)
from lifescore_core.application.analizar_punto import analizar_punto
from lifescore_core.application.calcular_mapa_calor import calcular_mapa_calor
from lifescore_core.application.obtener_configuracion_ui import construir_configuracion_ui
from lifescore_core.application.redactar_resumen_zona import redactar_resumen_zona
from lifescore_core.domain.models.preferencias_usuario import PreferenciasUsuario


def _obtener_contexto(peticion: Request) -> ContextoAplicacion:
    return peticion.app.state.contexto


ContextoDependencia = Annotated[ContextoAplicacion, Depends(_obtener_contexto)]


def crear_router() -> APIRouter:
    router = APIRouter()

    @router.get("/")
    def raiz() -> dict[str, str]:
        return {"status": "Online", "msg": "Bienvenido a la API de Tenerife LifeScore"}

    @router.get("/config")
    def obtener_configuracion(contexto: ContextoDependencia) -> dict:
        return construir_configuracion_ui(contexto.configuraciones)

    @router.post("/calculate", response_model=list[RespuestaPuntuacionHexagono])
    def calcular_mapa(
        peticion: PeticionPreferencias,
        contexto: ContextoDependencia,
    ) -> list[RespuestaPuntuacionHexagono]:
        resultados = calcular_mapa_calor(
            contexto.repositorio_hexagonos,
            contexto.configuraciones,
            _preferencias(peticion),
        )
        return [
            RespuestaPuntuacionHexagono(
                hex_id=resultado.identificador,
                score_final=resultado.puntuacion,
                color=resultado.color,
            )
            for resultado in resultados
        ]

    @router.post("/calculate-point", response_model=RespuestaPunto)
    def calcular_puntuacion_de_un_punto(
        peticion: PeticionPunto,
        contexto: ContextoDependencia,
    ) -> RespuestaPunto:
        resultado = _analizar(peticion, contexto)
        return RespuestaPunto(
            score=resultado.puntuacion,
            detalles=dict(resultado.conteo_efectivo),
        )

    @router.post("/explain-point", response_model=RespuestaResumen)
    def explicar_un_punto(
        peticion: PeticionPunto,
        contexto: ContextoDependencia,
    ) -> RespuestaResumen:
        resultado = _analizar(peticion, contexto)
        resumen = redactar_resumen_zona(
            resultado,
            _preferencias(peticion),
            contexto.proveedor_resumen,
        )
        return RespuestaResumen(resumen_ia=resumen)

    return router


def _preferencias(peticion: PeticionPreferencias) -> PreferenciasUsuario:
    return PreferenciasUsuario(sliders=peticion.sliders, checks=peticion.checks)


def _analizar(peticion: PeticionPunto, contexto: ContextoAplicacion):
    return analizar_punto(
        peticion.lat,
        peticion.lon,
        contexto.repositorio_puntos_interes,
        contexto.configuraciones,
        _preferencias(peticion),
    )
