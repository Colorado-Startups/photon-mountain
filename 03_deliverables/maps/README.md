# Corridor map data

The canonical Photon Mountain corridor boundary (`9` US Census TIGERweb roads, `92 sq mi`, `27.3 mi` span, `0.97x` Silicon Valley) and `53`-marker atlas. Method, sources, and locked conventions live in [`MAP_NOTES.md`](MAP_NOTES.md); **read that before editing any file here.**

```mermaid
flowchart LR
  CS["Colorado-Startups/website<br/>data/geo/regions.geojson (CC0 1.0)"] --> RING["212-vertex Census ring<br/>corridor_ring_latlng.json + felt_boundary.geojson"]
  OSM["OpenStreetMap markers<br/>53 sites · 7 categories (ODbL 1.0)"] --> ATLAS["photon_mountain_corridor.geojson<br/>photon_mountain_corridor.kml<br/>PhotonMountainMap.jsx<br/>photon_mountain_boundary_map.html"]
  RING --> ATLAS
  ATLAS --> SITE["photonmountain.co/map/ + index.html + Vision Infographic"]
```

## Licensing and attribution (read this before reusing the data)

> Boundary polygon traced from US Census Bureau TIGERweb road lines via Colorado Startups (CC0 1.0). Marker coordinates derived from OpenStreetMap. © OpenStreetMap contributors. This derivative database is made available under the Open Data Commons Open Database License (ODbL) v1.0: https://opendatacommons.org/licenses/odbl/1-0/

The `53` marker coordinates sit at OpenStreetMap building centroids or road anchors, while the boundary polygon is synced from Colorado Startups' US Census TIGERweb loop (`Colorado-Startups/website` `data/geo/regions.geojson`, `a1bd813`). That keeps the marker atlas files a **Derivative Database** under ODbL, not a Produced Work, because they are intended for extraction of the coordinates. Share-alike applies: any modified version you publish goes out under ODbL as well, with credit intact.

The rest of the repo is `CC0 1.0`; [`../../LICENSING.md`](../../LICENSING.md) lists every exception. Full license text: [`../../LICENSES/ODbL-1.0.txt`](../../LICENSES/ODbL-1.0.txt).

## Files and formats

| File | Scope | License / notes |
| --- | --- | --- |
| `photon_mountain_corridor.geojson` | Canonical set: `53` point markers plus `9`-road Census polygon (`212` ring vertices) | ODbL `1.0` notice in metadata (`53` markers parity-checked) |
| `photon_mountain_corridor.kml` | Same `53` markers and polygon for Google Earth and Maps | ODbL `1.0` notice in description |
| `index.html` | Interactive MapLibre map fetching `photon_mountain_corridor.geojson` (`92 sq mi`, `9` roads) | Carries no duplicate roster; published by Pages and synced with `photonmountain.co/map/` |
| `photon_mountain_boundary_map.html` | Self-contained Leaflet map with embedded `53`-marker roster and `212`-vertex ring | Parity-checked by `04_tools/marker_parity.py` |
| `PhotonMountainMap.jsx` | React Mapbox component carrying the `53`-marker roster and `9`-road legend | Parity-checked by `04_tools/marker_parity.py` |
| `felt_boundary.geojson` | Boundary polygon only (`92 sq mi`), ready for Felt upload | `CC0 1.0` (US Census TIGERweb) |
| `corridor_ring_latlng.json` | Boundary ring as `[lat, lon]` array synced from `Colorado-Startups/website` `data/geo/regions.geojson` (via `felt_boundary.geojson`) | `CC0 1.0` (US Census TIGERweb) |

## Four-file parity invariant

All four roster files carry the same **`53` markers**, name- and coordinate-identical across `7` two-word categories, guarded by `python3 04_tools/marker_parity.py`. Three expected format differences do not indicate drift:

| Rule | Why it differs by design |
| --- | --- |
| KML XML entities | Three names contain `&`, stored as `&amp;` and unescaped during comparison |
| KML rounding | Rounded coordinates match within five decimal places (`~1.1 m`) |
| HTML & JSX notes | Prefix `"<Category>. "` ahead of the GeoJSON `note` because GeoJSON stores `category` separately |
