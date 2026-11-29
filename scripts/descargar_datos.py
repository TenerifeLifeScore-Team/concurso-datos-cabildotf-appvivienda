#!/usr/bin/env python3
"""Descarga los datos de ejecución del proyecto desde las releases de GitHub.

Los datos no se versionan en el repositorio. Este script los obtiene desde los
assets de una release y los coloca en la ruta que necesita cada pieza:

    datos-crudos.tar.gz        -> etl-pipeline/data-raw/
    datos-limpios.tar.gz       -> etl-pipeline/data-clean/
    datos-procesados-etl.tar.gz -> etl-pipeline/data-processed/
    datos-backend.tar.gz       -> backend/data/
    grid-movil.geojson         -> mobile/assets/data/grid_tenerife.geojson

Uso:
    python scripts/descargar_datos.py                 # última release
    python scripts/descargar_datos.py --version v1.1.0 # release concreta
    python scripts/descargar_datos.py --force          # sobreescribe
"""

from __future__ import annotations

import argparse
import io
import json
import sys
import tarfile
import urllib.request
from pathlib import Path

REPOSITORIO_API = (
    "https://api.github.com/repos/TenerifeLifeScore-Team/concurso-datos-cabildotf-appvivienda"
)
RAIZ_REPOSITORIO = Path(__file__).resolve().parent.parent

ASSETS_TAR = {
    "datos-crudos.tar.gz": RAIZ_REPOSITORIO / "etl-pipeline" / "data-raw",
    "datos-limpios.tar.gz": RAIZ_REPOSITORIO / "etl-pipeline" / "data-clean",
    "datos-procesados-etl.tar.gz": RAIZ_REPOSITORIO / "etl-pipeline" / "data-processed",
    "datos-backend.tar.gz": RAIZ_REPOSITORIO / "backend" / "data",
}

ARCHIVOS_SUELTOS = {
    "grid-movil.geojson": RAIZ_REPOSITORIO / "mobile" / "assets" / "data" / "grid_tenerife.geojson",
}

PREFIJO_URL_SEGURA = "https://"


def obtener_ultima_release() -> dict:
    url = f"{REPOSITORIO_API}/releases/latest"
    with urllib.request.urlopen(url) as respuesta:
        return json.loads(respuesta.read().decode("utf-8"))


def obtener_release_por_version(version: str) -> dict:
    url = f"{REPOSITORIO_API}/releases/tags/{version}"
    with urllib.request.urlopen(url) as respuesta:
        return json.loads(respuesta.read().decode("utf-8"))


def extraer_tarball(bytes_tarball: bytes, destino: Path) -> None:
    destino.mkdir(parents=True, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(bytes_tarball), mode="r:gz") as archivo:
        miembros = archivo.getmembers()
        if any(m.name.startswith(("/", "..")) or "/../" in m.name for m in miembros):
            raise ValueError(f"Rutas inseguras en el tarball: {destino.name}")
        archivo.extractall(destino)


def descargar_asset(asset: dict, destino: Path, forzar: bool) -> None:
    es_tarball = asset["name"].endswith((".tar.gz", ".tgz"))
    if destino.exists() and not forzar:
        print(f"✓ ya presente, se omite: {destino}")
        return
    url = asset["browser_download_url"]
    if not url.startswith(PREFIJO_URL_SEGURA):
        raise ValueError(f"URL de descarga no segura: {url}")
    destino.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url) as respuesta:
        contenido = respuesta.read()
    if es_tarball:
        extraer_tarball(contenido, destino)
        print(f"✓ extraído en: {destino}")
    else:
        destino.write_bytes(contenido)
        print(f"✓ descargado: {destino}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--version",
        help="Etiqueta de la release (por defecto, la última publicada).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Sobreescribe los ficheros que ya existen.",
    )
    args = parser.parse_args()

    try:
        if args.version:
            release = obtener_release_por_version(args.version)
        else:
            release = obtener_ultima_release()
    except Exception as error:
        print(f"✗ No se pudo leer la release: {error}", file=sys.stderr)
        return 1

    etiqueta = release["tag_name"]
    assets = {asset["name"]: asset for asset in release.get("assets", [])}
    print(f"Release: {etiqueta} ({len(assets)} assets)")

    pendientes = {**ASSETS_TAR, **ARCHIVOS_SUELTOS}
    faltantes = [nombre for nombre in pendientes if nombre not in assets]
    if faltantes:
        print(f"✗ La release no contiene: {', '.join(faltantes)}", file=sys.stderr)
        return 1

    for nombre, destino in pendientes.items():
        try:
            descargar_asset(assets[nombre], destino, args.force)
        except Exception as error:
            print(f"✗ Error descargando {nombre}: {error}", file=sys.stderr)
            return 1

    print("Datos listos. El proyecto ya puede ejecutarse.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
