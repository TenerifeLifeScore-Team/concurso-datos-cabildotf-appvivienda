from pydantic import BaseModel, Field


class PeticionPreferencias(BaseModel):
    sliders: dict[str, float]
    checks: dict[str, bool] = {}


class PeticionPunto(PeticionPreferencias):
    lat: float = Field(ge=-90.0, le=90.0)
    lon: float = Field(ge=-180.0, le=180.0)


class RespuestaPuntuacionHexagono(BaseModel):
    hex_id: str
    score_final: float
    color: str


class RespuestaPunto(BaseModel):
    score: float
    detalles: dict[str, float]


class RespuestaResumen(BaseModel):
    resumen_ia: str
