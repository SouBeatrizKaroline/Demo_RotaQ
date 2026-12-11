"""Cliente Python para APIs publicas abertas (Nominatim, OSRM e Overpass OSM).

Permite ao backend do RotaQ consultar enderecos reais, rotas de pedestres reais
e refugios calmos reais (parques, bibliotecas e jardins) sem chaves pagas.
"""

from __future__ import annotations

import json
import urllib.parse
import urllib.request
from typing import Dict, List, Optional, Tuple

USER_AGENT = "RotaQ-Assistive-Router/1.0 (https://github.com/SouBeatrizKaroline/Demo_RotaQ)"


def _http_get_json(url: str, timeout: int = 12) -> dict | list:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def geocode_address(query: str) -> Optional[Tuple[float, float, str]]:
    """Converte endereco textual em coordenadas reais (lat, lon) via Nominatim OSM."""
    params = urllib.parse.urlencode({"q": query, "format": "json", "limit": 1})
    url = f"https://nominatim.openstreetmap.org/search?{params}"
    data = _http_get_json(url)
    if not data:
        return None
    item = data[0]
    return float(item["lat"]), float(item["lon"]), str(item.get("display_name", query))


def fetch_osrm_foot_routes(
    origin: Tuple[float, float],
    destination: Tuple[float, float],
) -> List[Dict]:
    """Busca rotas reais de pedestres e alternativas via API publica OSRM."""
    lat1, lon1 = origin
    lat2, lon2 = destination
    url = (
        f"https://router.project-osrm.org/route/v1/foot/"
        f"{lon1},{lat1};{lon2},{lat2}"
        f"?alternatives=true&overview=full&geometries=geojson&steps=true"
    )
    data = _http_get_json(url)
    return list(data.get("routes", []))


def fetch_calm_refuges_overpass(
    lat: float,
    lon: float,
    radius_m: int = 900,
) -> List[Dict[str, object]]:
    """Consulta refugios calmos reais (parques, bibliotecas, jardins) via Overpass API."""
    ql = (
        f"[out:json][timeout:12];"
        f"("
        f'node["leisure"~"park|garden"](around:{radius_m},{lat},{lon});'
        f'node["amenity"="library"](around:{radius_m},{lat},{lon});'
        f");out body 15;"
    )
    url = "https://overpass-api.de/api/interpreter?" + urllib.parse.urlencode({"data": ql})
    data = _http_get_json(url)
    refuges = []
    for el in data.get("elements", []):
        tags = el.get("tags", {})
        refuges.append(
            {
                "name": tags.get("name", "Espaco calmo mapeado no OpenStreetMap"),
                "type": tags.get("amenity") or tags.get("leisure") or "refugio",
                "lat": el.get("lat"),
                "lon": el.get("lon"),
            }
        )
    return refuges
