import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.adapters.presentation.rutas import crear_router
from backend.app.config import ConfiguracionAplicacion, cargar_configuracion
from backend.app.contexto import construir_contexto
from lifescore_core.ports.proveedor_resumen_ia import ProveedorResumenIA

logger = logging.getLogger(__name__)


def crear_app(
    configuracion: ConfiguracionAplicacion | None = None,
    proveedor_resumen: ProveedorResumenIA | None = None,
) -> FastAPI:
    config = configuracion or cargar_configuracion()

    @asynccontextmanager
    async def lifespan(aplicacion: FastAPI) -> AsyncIterator[None]:
        aplicacion.state.contexto = construir_contexto(config, proveedor_resumen)
        yield

    aplicacion = FastAPI(
        title="Tenerife LifeScore API",
        lifespan=lifespan,
    )
    aplicacion.add_middleware(
        CORSMiddleware,
        allow_origins=list(config.origenes_cors),
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    aplicacion.include_router(crear_router())
    return aplicacion


app = crear_app()
