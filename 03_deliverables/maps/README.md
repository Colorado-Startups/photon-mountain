# Corridor map data

The definitive Photon Mountain corridor boundary and marker atlas. Method, sources, and every locked convention are in `MAP_NOTES.md`; **read that before editing any file here.**

## Licensing and attribution (read this before reusing the data)

> Boundary polygon traced from US Census Bureau TIGERweb road lines via Colorado Startups (CC0 1.0). Marker coordinates derived from OpenStreetMap. © OpenStreetMap contributors. This derivative database is made available under the Open Data Commons Open Database License (ODbL) v1.0: https://opendatacommons.org/licenses/odbl/1-0/

The 53 marker coordinates sit at OpenStreetMap building centroids or road anchors, while the boundary polygon is synced from Colorado Startups' US Census TIGERweb loop (`Colorado-Startups/website` `data/geo/regions.geojson`). That keeps the marker atlas files a **Derivative Database** under ODbL, not a Produced Work, because they are intended for extraction of the coordinates. Share-alike applies: a modified version you publish goes out under ODbL as well, with the credit intact.

The rest of the repo is CC0 1.0; `../../LICENSING.md` lists every exception. The license text is at `../../LICENSES/ODbL-1.0.txt`.

`photon_mountain_corridor.geojson` and `photon_mountain_corridor.kml` carry the ODbL notice in their own metadata, so it survives the file being copied out on its own. `felt_boundary.geojson` carries the boundary polygon alone under CC0 1.0 (US Census Bureau TIGERweb). `corridor_ring_latlng.json` is a bare coordinate array synced from the US Census TIGERweb boundary polygon.

## The files

| File | What it is |
|---|---|
| `photon_mountain_corridor.geojson` | The canonical set: 53 point markers plus the boundary polygon. |
| `photon_mountain_corridor.kml` | The same 53 markers for Google Earth and Maps. |
| `index.html` | The interactive MapLibre map in the Photon Mountain identity. It fetches `photon_mountain_corridor.geojson` at load, so it carries no copy of the roster. `.github/workflows/pages.yml` publishes both at `/map/`. Serve this folder over HTTP to open it locally. |
| `photon_mountain_boundary_map.html` | Self-contained Leaflet map, opens in a browser. |
| `PhotonMountainMap.jsx` | React component carrying the same roster. |
| `felt_boundary.geojson` | Boundary polygon only, for import into Felt. |
| `corridor_ring_latlng.json` | The boundary ring as a bare `[lat, lon]` array. |

## The invariant

All four roster files carry the same **53 markers**, name- and coordinate-identical, across seven two-word categories. `../../04_tools/marker_parity.py` checks this. Three things that look like drift but are not:

- **KML escapes XML entities.** Three names contain `&`, stored as `&amp;`. Unescape before comparing.
- **KML rounds coordinates**, to between three and six decimal places. Compare at five decimals, about 1.1 m, which passes the rounding and still catches a real move.
- **Notes differ by design between formats.** The HTML and JSX notes are `"<Category>. "` plus the GeoJSON note, because GeoJSON keeps `category` as its own property instead. The parity checker enforces that relationship rather than demanding identical strings.

Anything else that differs is real drift, and the roster is wrong somewhere.
