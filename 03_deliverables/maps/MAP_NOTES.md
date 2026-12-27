# Corridor boundary map · method and sources
*Updated 2026-12-27. Canonical boundary synced to Colorado Startups' eight-road US Census TIGERweb loop.*

## Map inclusion rule (the compute-nexus test; locked by Paul 2026-07-05)

A site earns a dot only if its headline work is (a) light or photonics itself, or (b) generates, stores, moves, or cools the electricity that powers the computing corridor. Clean-energy work whose output is transport fuel or vehicles (biofuels, EV drivetrains) does not qualify, even though it is "energy," because it does not power or cool compute. Cooling counts (data centers need it). Wind and water are noted in popups where they co-locate but do not earn their own dots. No private companies. No dot without a thesis tie. This rule reproduces every case decision to date: solar, fusion, grid/ARIES, hydrogen storage, thermal/cooling, photonics, and quantum optics pass; NLR's biofuels (IBRF, FTLB) and vehicle electrification (VTIF) fail.

## Pending pins and dated statuses (check before external use; no scheduled task, per Paul 2026-07-05)

Approximate pins awaiting better imagery or site plans: Quantum Commons PIC Fab (campus pin; building not yet visible in imagery), NLR EMAPS (east side of campus, under construction, completion expected 2027), STEP (campus extent), RAIL (placed from the campus map), Flatirons Control Center (sited from builder descriptions), Quantum Commons Labs (georeferenced from satellite imagery), Glo Park (development parcel), plus the address-anchored Mines dots (CoorsTek Center, Colorado Fuel Cell Center; pins welcome). Dated statuses to re-verify when touched: Glo Park's projected early-2026 opening (per 2023 reporting), the CoCo train's November 2026 ballot question, NCAR's NSF restructuring review, CU Denver's Engineering, Design and Computing Building (unverified, project pages taken down), Quantum Commons fab and labs build-out through 2026, NQN completion (2028-29), and EMAPS completion (2027).

## Revision 11 (2026-12-27): Brand v5 light-only Prism palette, dragon crest, and navy shadows

Applied Brand v5 (`Colorado-Startups/brand@v5.12.0`, pinned in `brand.lock.json`) across the corridor atlas without modifying any coordinates, notes, or the 53-marker roster. In `index.html`, removed the dark-theme rules and dark basemap (Decision 69: light only, Positron basemap), replaced the Summit Sun header SVG with the pinned white dragon crest (`crest.png`) and favicon (`favicon.ico`) copied by `.github/workflows/pages.yml`, and updated boundary and marker colors to Prism tokens (`#FFD100` fill, `#001970` casing, `#9E8107` line). In `photon_mountain_boundary_map.html` and `PhotonMountainMap.jsx`, replaced `#000` shadows and dark UI panels with light cards and navy-alpha shadows (`rgb(0 25 112 / 0.16)` and label halos at `0.85`/`0.9`), and aligned marker/polygon hexes with Brand v5. `04_tools/marker_parity.py` remains green across all four roster files.

## Revision 10a (2026-12-27): retire external Felt map and redundant ring exports

Per Paul (2026-12-27), the external Felt map is retired. Maps now live on `https://photonmountain.co/map/` (Webseidon 3D, `@cs/webseidon/map` in `Colorado-Startups/website`) and the self-hosted MapLibre atlas (`03_deliverables/maps/index.html`, GitHub Pages `/map/`). This matches `Colorado-Startups/brand` (`plan-r4.md`), which keeps maps self-drawn by the sites rather than hosted on Felt. Deleted the redundant `felt_boundary.geojson` and `corridor_ring_latlng.json` exports so `photon_mountain_corridor.geojson` is the single boundary GeoJSON in this repo. The four-file `marker_parity.py` invariant across GeoJSON, KML, HTML, and JSX stays intact at 53 markers.

## Revision 10 (2026-12-27): boundary continues on CO-72 (W 64th Ave and Ward Rd) to I-70

Per Paul (2026-12-27), the boundary continues along CO-72 (east on W 64th Ave and south on Ward Rd) directly to I-70. It no longer turns west from CO-72 and Indiana St onto CR 15 (McIntyre St) and CO-58. The polygon is synced from Colorado Startups' US Census Bureau TIGERweb trace (`Colorado-Startups/website` commit `70a06a2918e8d9d37f3e564c92c2be07df518396`, PR `#601`) so both sites draw the same ring.

The eight roads, in loop order:

1. CO-93 and Broadway (Golden to north Boulder at US-36)
2. US-36 and 28th St (north Boulder south to McCaslin Blvd)
3. McCaslin Blvd and Indiana St (south to CO-72 / W 64th Ave)
4. CO-72 (east on W 64th Ave and south on Ward Rd to I-70)
5. I-70 (east to Brighton Blvd)
6. Brighton Blvd (southwest to Broadway in Denver)
7. Broadway (south to W Colfax Ave)
8. W Colfax Ave (I-70 Bus) and US-6 (west to CO-93 in Golden)

Measured on the Census ring per `website/scripts/geo/build.mjs`: **97 sq mi**, **27.3 mi** widest span, and **1.02 times** Silicon Valley's 95 sq mi US-101 and I-280 yardstick across **202 vertices**. All 53 point markers and their notes stay unchanged (zero markers change inside/outside status), and `04_tools/marker_parity.py` passes across all four roster files.

## Revision 9 (2026-12-11): boundary updated to North Broadway and W Colfax Ave (I-70 Bus)

Per Paul (2026-12-11), the boundary runs north along Broadway in Boulder to US-36 (`N Foothills Hwy`), dropping the Pearl St shortcut. On the south side, it follows W Colfax Ave (I-70 Bus) and US-6 from Broadway in Denver back to CO-93 in Golden. The polygon is synced directly from Colorado Startups' US Census Bureau TIGERweb trace (`Colorado-Startups/website` commit `a1bd813f412120361d37509a18e3a647fc3a6ba2`) so both sites draw the same ring.

The nine roads, in loop order:

1. CO-93 and Broadway (Golden to north Boulder at US-36)
2. US-36 and 28th St (north Boulder south to McCaslin Blvd)
3. McCaslin Blvd and Indiana St (south to W 64th Ave)
4. W 64th Ave and McIntyre St (south to CO-58)
5. CO-58 (east to I-70)
6. I-70 (east to Brighton Blvd)
7. Brighton Blvd (southwest to Broadway in Denver)
8. Broadway (south to W Colfax Ave)
9. W Colfax Ave (I-70 Bus) and US-6 (west to CO-93 in Golden)

Measured on the Census ring per `website/scripts/geo/build.mjs`: **92 sq mi**, **27.3 mi** widest span, and **0.97 times** Silicon Valley's 95 sq mi US-101 and I-280 yardstick across **212 vertices**. All 53 point markers, their Revision 7k decision-included colors, and their notes stay unchanged, and `04_tools/marker_parity.py` passes across all four roster files. Boulder Municipal Building sits 2 m at the Broadway line and Denver City and County Building sits 78 m south of W Colfax Ave; both remain corridor sites by decision. The live Felt map still needs this updated ring as well as Revision 7z's four and Revision 8a's seven note edits.

## Revision 8a (2026-11-16): the 7z building facts re-checked; seven note corrections

Every note Revision 7z left unchecked was read against a primary source on 2026-11-16. Seven notes changed, each byte-identical across the GeoJSON, KML, HTML and JSX:

- **NLR South Table Mountain.** The building count is dropped, because no NLR page gives one. The acreage stands, per NLR.
- **CU Denver.** CityCenter works from Room 1110, per CU Denver. Smart Futures Lab paused its incubator and accelerator after its EDA funding ended, per the lab.
- **Colorado Fuel Cell Center.** Mines and NLR now partner through the Golden Nexus, which includes USGS, per Mines.
- **MSU Denver AES Building.** York lists a facility there in its FY2025 annual report. Its headquarters is in Greenwood Village, per the same filing.
- **Discovery Learning Center.** The NCF is now part of COSINC, which serves more than 370 users, per CU Boulder. The old "100-plus researchers" is dropped.
- **NIST Building 3.** The National Academies date occupancy to May 2018, and NIST's 2026 master plan dates completion to 2017. The note names both.
- **STEP.** "Renovation underway" is dropped. No 2025 or 2026 NLR source gives its status.

Confirmed unchanged: NIST's 206 acres and Buildings 1 and 24, per NIST's May 2026 master plan. ESIF's 185,000 sq ft and 15 labs, and the Flatirons Campus's 305 acres, per NLR. Venture Partners, per CU. The Old Main (1876) and Guggenheim (1906) dates, per CU and Mines. Building 1's Central Radio Propagation Laboratory name was found only in search results. The roster stays at 53 markers, and `04_tools/marker_parity.py` passes. The live Felt map needs these seven edits as well as 7z's four.

## Revision 8 (2026-11-15): an interactive MapLibre page in the identity; no roster, geometry or convention change

`index.html` is a new MapLibre GL page that fetches `photon_mountain_corridor.geojson` at load. It carries no copy of the roster, so the four-file invariant and `04_tools/marker_parity.py` are unchanged. `.github/workflows/pages.yml` publishes the page and that one GeoJSON at `/map/` on the repo's GitHub Pages site.

| Layer | What it draws | Source |
|---|---|---|
| Basemap | OpenFreeMap `positron` (light scheme) and `dark` | tiles.openfreemap.org, OpenMapTiles schema, OpenStreetMap data |
| Relief | Mapterhorn hillshade, under the place names | tiles.mapterhorn.com |
| Boundary | Fill at 0.18. Glow: width 14, blur 6, opacity 0.45. Casing: Summit Night, width 5.5, opacity 0.6. Line: width 3. Round joins and caps, all under the place names | the GeoJSON polygon, the full trace (1,679 vertices per revision 7x) |
| Markers | The seven categories, styled per revision 7x, with a legend that toggles each and shows its count | the GeoJSON points |
| Building tier | The 14 building-level dots appear at zoom 14 and closer, per revision 7s | names listed in the page |
| Popups and site list | Each marker's `note` as text, built with `textContent`; the list beside the map is the accessible alternative | the GeoJSON `note` |
| Facts panel | The eight roads, 170 sq mi, 25.4 mi across, 1.79 times Silicon Valley's US-101 and I-280 loop | Colorado Startups' US Census re-trace, `data/geo/regions.geojson` at commit `37232431f9bab6a2a3cb2e09701642f40b446187` |

Decisions, each reversible in the page alone:

- **The line is violet, not Alpenglow.** Revision 7x already spends Alpenglow on the National Lab dots and the fab rings, and the identity allows one Alpenglow moment per piece. The palette names "a violet laser line", so the boundary is Laser Violet on the light basemap and Violet Bright on the dark one.
- **On-light variants on the light basemap.** Positron's ground is `rgb(242,243,240)`, per its style JSON. Against it Alpenglow scores 2.90, under the 3:1 floor for graphics, so National Lab dots and the fab rings use Alpenglow Deep there. Government Hall's Snowfield dot gets a Summit Night ring, since its fill vanishes on that ground. The dark basemap keeps revision 7x's colors as recorded.
- **The building tier is named in the page.** The GeoJSON is a flat roster with no tier flag, and this revision leaves the data untouched. The page lists the 14 names, which match the JSX `bldg` markers exactly, and logs a console warning if a name stops matching the roster.
- **Boundary layers sit under the first place-label layer, not the first symbol layer.** In OpenFreeMap's dark style the first symbol layer comes before the road layers. Inserted there, the boundary sat under the black highways it runs along.

Contrast, computed with `brand_tokens.contrast_ratio` on 2026-11-15. A dot passes when its fill or its ring clears 3:1 against the basemap ground (WCAG 1.4.11, the same 3.0 floor `check_pairing(large=True)` applies).

| Category | Light: fill / ring on `#F2F3F0` | Dark: fill / ring on `#0C0C0C` |
|---|---|---|
| National Lab | 4.70 / 1.11 | 6.30 / 1.14 |
| University Lab | 3.91 / 1.11 | 4.49 / 1.14 |
| Fabrication Facility | 1.05 / 4.70 | 16.77 / 6.30 |
| Innovation Campus | 3.06 / 1.11 | 5.73 / 1.14 |
| University Campus | 6.51 / 3.06 | 2.70 / 5.73 |
| Government Hall | 1.04 / 15.41 | 18.27 / 1.14 |
| Transit Station | 6.11 / 1.04 | 2.87 / 18.27 |
| Boundary line | 3.91 | 5.73 |

The panel text passes `check_pairing` at the 4.5 body floor in both schemes. The pairings: Summit Night on White 17.17, Granite on White 6.81, Violet Deep links on White 7.26, White on Summit Night 17.17, the derived on-dark secondary text 11.82, and Violet Bright links on Summit Night 5.03. Every hex in the page is a `brand_tokens.py` value: the ten palette colors plus the hairline rule and the two derived on-dark text roles.

Checked by hand in the built-in browser, served on port 3314. All 53 markers loaded with the right category counts (20, 10, 2, 6, 4, 5, 6), and the list holds 53 rows. The NLR building dots showed at zoom 15.2 and 14.2 and were gone at 13.2. The ring sat on Foothills Pkwy and US-36 at street zoom. The page had no horizontal scroll at 400 px. The only console warnings came from the basemap: a bare OpenFreeMap dark style with none of this page's layers raised the same `wood-pattern` warning. The live Felt map is unchanged and still needs revision 7z's four note edits.

## Revision 7z (2026-11-12): fact gate before the repository went public; four note corrections

A `pm-fact-guardrails` pass on the marker notes, run before the repository went public. Four notes changed, each byte-identical across the GeoJSON, KML, HTML and JSX:

- **NCAR Mesa Laboratory.** "Under NSF restructuring review" understated it. NSF announced a breakup of NCAR in December 2025 and invited bids to own Mesa Lab in January 2026. UCAR sued in March 2026, and a June 2026 injunction paused one transfer, per Boulder Reporting Lab and BizWest.
- **Glo Park.** "In development" overstated it. As of October 2025 the parcel sat vacant, and the state was weighing apartment proposals for it, per BusinessDen.
- **Quantum Commons Labs.** The no-opening-notice date moved from July to November 2026.
- **NIST Precision Measurement Laboratory.** The name is Katharine Gebbie, not Katherine. The building is 283,000 sq ft per its builder, Whiting-Turner, and 297,000 per HDR; the note now names the builder as its source.

The roster stays at 53 markers. No coordinate, category or convention changed, and `04_tools/marker_parity.py` passes across all four files. The live Felt map still carries the old text for these four notes and needs the same edits.

Some notes were not re-checked this pass, because the search budget ran out. They are mostly stable building facts:

- NIST Buildings 1, 3 and 24, and the campus acreage
- the NLR campus and ESIF figures, and the Flatirons acreage
- the CU Denver, Venture Partners, NEXUS and York Space items
- NCF's researcher count, and the Old Main and Guggenheim dates STEP's "renovation underway" rests on 2023 sources. Those notes carry their July verification.

## Revision 7y (2026-10-05): figures in this log attributed; no roster, geometry, or convention change

This file carried eight figures with no attribution cue, which the voice lint flagged as FAILs. Nothing was wrong with the numbers; the revision log had just not been held to the same standard as the map data. Seven were fixed by reusing the attribution the live map data already carries, not by inventing a source: RAIL's 15,700 sq ft and ESIF's 15 partner labs are per NLR, the NIST Boulder Microfabrication Facility's 18,000 sq ft is per NIST, the NQN addition's 3,600 sq ft is per CU, and the superseded EMAPS figures are per the 2023 NLR article the entry already named.

Two needed a search. The Labriola Innovation Hub's $19.4M is reported by Tradeline and the Mines newsroom; its floor area varies by source, so the entry now says about 37,000 sq ft per the project architect and notes the general contractor's 35,000. CU Boulder's $20M National Quantum Nanofab award from NSF is per CU Boulder Today, which the entry's own source list already named.

One change was not a lint fix. Revision 7g's roster line gave the marker total and then listed bare counts by category, with no indication they were layer tallies. Counting the map's own layers is fine, but a bare count of national labs reads as a claim about how many the corridor has, which is a different and much bigger assertion. The line now names each layer explicitly, which removes the ambiguity as well as the finding. The lesson generalizes: a roster count and a corridor claim look identical on the page, so the layer has to be named.

The roster stays at 53 markers. No coordinate, category, note, or convention changed, and `04_tools/marker_parity.py` still passes across all four files.

## Revision 7x (2026-09-22): the atlas published to Felt; no roster or convention change

The atlas was published as a live Felt map: https://felt.com/map/Photon-Mountain-the-corridor-built-with-light-OSOsyDNWTDe1acx9BDkkJ4D, set to view-only by link. **Nothing in this folder changed.** The roster is the same 53 markers in the same seven categories at the same coordinates; no locked convention was touched. This entry records the publication and the two decisions it forced.

Layer split. One layer per locked category, seven in all, over the boundary polygon on a dark basemap, so a reader can toggle a category off. Each dot carries its GeoJSON `note` in the popup, which keeps the per-marker honesty framing (approximate pins, campus pins, horizon items) attached to the dot rather than stranded in this file. Marker styling comes from `04_tools/brand_tokens.py`: National Lab Alpenglow, University Lab Laser Violet, Innovation Campus Violet Bright, University Campus Violet Deep ringed in Violet Bright, Transit Station Granite ringed in Snowfield, Government Hall Snowfield, and the two Fabrication Facility dots in Dawn Tint with a 3 px Alpenglow ring at the largest radius, so the fab reads as the corridor's headline asset.

Boundary simplification, and why. Felt's presigned upload endpoint sits outside the sandbox's network allowlist, so the file-upload path was unavailable and the layers went in as inline GeoJSON instead. The boundary ring is 1,679 vertices per `photon_mountain_corridor.geojson`, which put it over a practical size limit for an inline paste. The published ring is therefore simplified to 207 vertices at an 8 m Douglas-Peucker tolerance, the same tolerance `photon_mountain_boundary_map.html` already uses for its own display ring. **The full trace stays canonical in `photon_mountain_corridor.geojson` and `photon_mountain_corridor.kml`.** Treat the Felt boundary as a display ring, not as the measurement, exactly as the HTML map's ring is treated. Anyone re-publishing should say so.

Same day, the atlas also became the source for a generated vision infographic at `../infographics/photon_mountain_vision_build.py`, which reads this folder's GeoJSON directly. A roster change now regenerates that page, so `04_tools/marker_parity.py` guards one more consumer than it did.

## Revision 7w (2026-07-06): Rev 7v fact gate closed; four status corrections and NLR figure attribution

The pm-fact-guardrails pass on the four map files found four dated-status items to fix; all four were re-searched this session against primary or credible sources and mirrored byte-identically across the HTML, JSX, GeoJSON, and KML. (1) Beck Venture Center: "opened April 2023" corrected to "opened April 2024," verified against the Mines Newsroom "Beck Venture Center opens" article (grand opening April 4, 2024; article dated April 2, 2024); the 57-startups one-year mark now lands April 2025, consistent. (2) EMAPS: "127,000 sq ft" changed to "129,000 sq ft," with both figures now disclosed and attributed (129,000 per the JE Dunn / SmithGroup topping-out release and CCD Magazine, Aug 2025; NREL's own Sept 2024 groundbreaking release said 127,000). (3) Quantum Commons Labs: reworded to keep operating-vs-opening honest, the Aug 2025 grand-opened building is the offices/coworking/administration building per the Governor's office, and the 17,000 sq ft of open-access quantum labs are the next phase (a few months out as of Aug 2025 reporting; no opening notice found as of July 2026). (4) Flatirons Control Center: "completed 2025" changed to "delivered December 2024 per builder Mortenson" (Mortenson project page lists completion 12/16/2024). Per Paul (this session), "per NLR" attribution cues were added to the bare NLR building figures: the South Table Mountain "327 acres, 17 buildings," ESIF's "185,000 sq ft / 15 partner-accessible laboratories," RAIL's "15,700 sq ft," and Flatirons' "305 acres." Cross-file check: all four files carry 53 point markers (14 building-tier), rosters name- and coordinate-identical, notes byte-identical, KML well-formed, zero em dashes. pm-fact-guardrails re-run returns Clean. Roster unchanged at 53; no locked convention changed. Sources: minesnewsroom.com; nrel.gov news release (Sept 2024); jedunn.com and ccdmag.com (Aug 2025); colorado.gov Governor's office (Aug 2025); Denver Gazette (Aug 29 2025); mortenson.com project page.

## Revision 7v (2026-07-05): compute-nexus rule locked; biofuels and vehicle dots removed

Paul locked the map inclusion rule (see the compute-nexus test at the top of this file) and applied it to the NLR South Table Mountain campus. Removed: the Integrated Biorefinery Research Facility (IBRF, biofuels; added in 7q under the looser "anything energy" reading, before the rule tightened) and the Vehicle Testing and Integration Facility (VTIF, vehicle electrification; its V2G grid tie is real but secondary to a transportation mission). The Field Test Laboratory Building (FTLB, the campus's original building, primarily biomass and biofuels with an algae greenhouse; houses the IBRF) was reviewed and left off for the same reason, closing the last unmarked NLR building from Paul's aerial. TTF (Thermal Test Facility) kept and its note updated to name data-center cooling explicitly (Paul: cooling is needed for AI data centers). Counts: National Lab 20, University Lab 10, Transit 6, Innovation Campus 6, Government Hall 5, University Campus 4, Fabrication Facility 2. Building-tier dots: 14. Roster: 53 markers.

## Revision 7u (2026-07-05): NIST CTL added; Building 1 and campus notes enriched from the National Academies assessment

The National Academies' 2023 Technical Assessment of NIST's capital facility needs (Appendix C, nationalacademies.org/read/26684/chapter/12) documents the Boulder campus building by building, and it resolved the annex question under Paul's four-pillar filter (photons, light, energy, compute). Added: the Communications Technology Laboratory (Building 3), renovated and reopened 2018, home of the 5G Coexistence Testbed (millimeter-wave, Wi-Fi, and IoT spectrum-sharing metrology in anechoic and reverberation chambers); dot at the OSM Building 3 centroid (39.99180, -105.26466), building-tier. Enriched: the Building 1 popup now names its microwave photonics lab (quantum entanglement of microresonators, Physics World 2021 Breakthrough of the Year), quantum sensor fabrication and packaging, and NIST's optical fiber power calibration service; the campus popup folds in Building 2's semiconductor-reliability electron microscopy and Building 24's spintronics work toward low-power memory (that building is deteriorated and slated for replacement, so no dot). Left off as out of scope or non-research: Buildings 2A, 4, 5, 21, 25, 91, 111-113 (temporary offices, garage, shops) and the Central Utility Plant. Counts: National Lab 22, University Lab 10, Transit 6, Innovation Campus 6, Government Hall 5, University Campus 4, Fabrication Facility 2. Building-tier dots: 16. Roster: 55 markers.

## Revision 7t (2026-07-05): JILA pin corrected onto the JILA tower

Paul's aerial review caught the JILA dot about 250 m west of the building. The Revision 7 address-anchored pin (440 UCB, 40.00778, -105.27100) had landed on the CIRES building (Cooperative Institute for Research in Environmental Sciences, the CU-NOAA joint institute, which OSM places at 40.00779, -105.27148). JILA's tower is mapped in OSM as "Joint Institute for Lab Astrophysics" at 40.00727, -105.26860, attached to the southwest side of Duane Physics, and the dot now sits there with the correction disclosed in the popup. Old Main and Duane were verified correct in the same review. CIRES itself is left unmapped (environmental science, off the light-energy-compute thesis); flag for Paul if the NCAR precedent argues otherwise. Roster: 54 markers, unchanged.

## Revision 7s (2026-07-05): NIST Building 1 added; building dots now zoom-tiered

NIST Building 1 (the Radio Building) added as a National Lab building dot at OSM centroid 39.99504, -105.26283: the Central Radio Propagation Laboratory building, dedicated by President Eisenhower in 1954, National Register-eligible, historic home of the atomic clock work, and current home of NTIA's Institute for Telecommunication Sciences, the third federal lab on the 206-acre Department of Commerce campus (sources: nist.gov historic preservation pages, its.ntia.gov, boulder.doc.gov). The NIST campus note now names all three agencies. Display change in the HTML and JSX only: the fifteen building-level dots on lab campuses (twelve NLR South Table Mountain buildings, the Flatirons Control Center, NIST PML, NIST Building 1) render in a zoom-tiered layer that appears at zoom 14 and closer, so the corridor view stays clean and campus detail rewards zooming in; campus anchor dots stay visible at all zooms. GeoJSON and KML remain flat rosters with no tiering. Counts: National Lab 21, University Lab 10, Transit 6, Innovation Campus 6, Government Hall 5, University Campus 4, Fabrication Facility 2. Roster: 54 markers.

## Revision 7r (2026-07-05): Quantum Commons split into labs and fab

Per Paul, Quantum Commons is now two dots. The Quantum Commons Labs building (Innovation Campus): the campus's first major building, grand-opened August 2025 per the Governor's office, a renovated laboratory building carrying the 17,000 sq ft of open-access quantum labs (solid-state and AMO) with a Class IV laser lab in the Flintco/Page construction scope; georeferenced from current satellite imagery at approximately 39.8617, -105.2060, about 30 m north of the campus pin. The Quantum Commons PIC Fab (Fabrication Facility) keeps the owner-provided campus pin (39.86143, -105.20616): a 10,000 sq ft fabrication and cleanroom building for prototyping and low-volume manufacturing, coming online 2026 per Elevate Quantum, in build-out and not operating at volume; its building footprint is not yet identifiable in imagery, so the dot is flagged campus-pin-pending. Sources: colorado.gov Governor's office grand-opening release (Aug 2025), elevatequantum.org/quantum-commons, Mile High CRE (Flintco/Page scope), CCD Magazine (Sept 2024 groundbreaking). Counts: National Lab 20, University Lab 10, Transit 6, Innovation Campus 6, Government Hall 5, University Campus 4, Fabrication Facility 2. Roster: 53 markers.

## Revision 7q (2026-07-05): NLR campus fully broken out; Flatirons re-anchored; Control Center and EMAPS added

Per Paul: every NLR South Table Mountain facility tied to light, energy, or compute now carries its own National Lab dot. Added at OSM building centroids: S&TF (photovoltaics and materials, 2006), SRRL (solar irradiance measurement on the mesa), the High-Flux Solar Furnace, SIMTA (mesa-top solar test area), OTF (outdoor PV module testing), TTF (building energy and thermal systems), IBRF (pilot-scale biofuels; roughly $20M IRA-funded modernization per NLR 2023), and VTIF (vehicle electrification and vehicle-to-grid). EMAPS added with horizon framing at an approximate east-side location (pin welcome): Energy Materials and Processing at Scale, 127,000 sq ft, $224M, broke ground Sept 2024, topped out Aug 2025, completion expected 2027 (sources: nrel.gov news release Sept 2024, CCD Magazine, Mile High CRE); this supersedes the 7p campus-note figures of 120,000 sq ft and $165M, which came from the 2023 article. The Flatirons Campus dot moved from the published entrance GPS point (which rendered on the road, per Paul's review) to the main building cluster (39.91320, -105.22680, OSM anchors), and its note now leads with ARIES (grid, storage, hydrogen, solar) while noting the wind turbine and water-power facilities for completeness; wind and water are not the corridor focus (Paul's rule, this date). The Flatirons Control Center added (completed 2025 per Mortenson and HDR; 8,000 sq ft control room and data center for ARIES, interconnected with ESIF; sited just north of the main road east of the 5 MW dynamometer per Mortenson and 360 Engineering, flagged approximate). Counts: National Lab 20, University Lab 10, Transit 6, Government Hall 5, Innovation Campus 5, University Campus 4, Fabrication Facility 2. Roster: 52 markers.

## Revision 7p (2026-07-05): RAIL pinned from the official campus map; JILA and Duane split; Flatirons note corrected

Four changes per Paul. RAIL (NLR Research and Innovation Laboratory) is now dotted: the official NLR South Table Mountain campus map PDF (nlr.gov extranet) places it just west of the Café, north of Urban Street; cross-referenced against OSM building anchors that puts it at approximately 39.7403, -105.1737, flagged approximate. It opened May 2023 (Granholm and Polis ribbon-cutting; NLR newsroom), 15,700 sq ft of flexible wet-lab space per NLR, and qualifies under the broadened energy thesis (plastics upcycling, next-generation batteries, advanced energy materials). JILA and Duane Physics are split into two University Lab dots per the separate-address rule (attached buildings, but distinct buildings and addresses; Duane at OSM centroid 40.00797, -105.26754); JILA's note now points at Duane instead of folding it. The Flatirons Campus note is corrected per the same NLR article: 305 acres, formerly the National Wind Technology Center, now wind plus solar, water, and hydrogen research and the ARIES platform, with an 8,000 sq ft Control Center under construction as of 2023; still one dot (test site, not a building campus). The South Table Mountain campus note now carries the planned EMAPS building (120,000 sq ft and about $165M, both per the 2023 NLR article, east side of campus) as a horizon item, not mapped. Project scope note: CLAUDE.md's Scope section was broadened the same day to "light, energy, and compute" per Paul; under it, the remaining NLR named facilities (SRRL, High-Flux Solar Furnace, S&TF, TTF, OTF, IBRF, VTIF, SIMTA) all arguably qualify, and the open question of whether to dot all of them or only flagships is pending Paul. Counts: National Lab 10, University Lab 10, Transit 6, Government Hall 5, Innovation Campus 5, University Campus 4, Fabrication Facility 2. Roster: 42 markers.

## Revision 7o (2026-07-05): NIST PML, LASP LSTR, and the DLC broken out; thesis broadened to energy and light

Three building dots added per Paul, extending the 7n building-breakout practice to the NIST campus and the CU campuses. NIST Precision Measurement Laboratory (Building 81, now the Katherine Gebbie Laboratory) gets a National Lab dot at OSM centroid 39.99424, -105.26361: PML and the BMF are one building (the BMF is the 18,000 sq ft ISO 5 cleanroom inside PML per NIST, opened 2012; sources: nist.gov PML and BMF pages, Whiting-Turner project page), so one dot per the same-building rule; it sits west of the Broadway line with the rest of the campus, decision-included. The NIST campus note now points to the PML dot instead of carrying the BMF inline. LASP Space Technology Research Center (LSTR, 1234 Innovation Dr, CU East Campus) gets a University Lab dot at OSM centroid 40.00905, -105.24743, un-folding the last 7e fold on East Campus. The Gallogly Discovery Learning Center (1095 Regent Dr, part of the Engineering Center complex) gets a University Lab dot at 40.00755, -105.26179; its named lab is the Nanomaterials Characterization Facility, and ECEE's photonics and quantum engineering groups sit in the adjacent Engineering Center, where no standalone named lab was verified (so the EC itself stays undotted). Anchoring rule confirmed by Paul: separate addresses get separate dots; same building, one dot. Thesis note: Paul broadened the corridor thesis to energy and light (photons, solar, fusion, fiber optics; wind when it powers compute; space when it involves solar or compute). Fringe cases (RAIL, NLR Flatirons breakouts, Xcimer, JILA vs Duane) are pending his call and logged in the next revision when decided. Counts: National Lab 9, University Lab 9, Transit 6, Government Hall 5, Innovation Campus 5, University Campus 4, Fabrication Facility 2. Roster: 40 markers.

## Revision 7n (2026-07-05): STEP added; NLR campus buildings broken out; CU Denver EDC still unverified

Three changes per Paul. First, the South Table Mountain Energy Park (STEP) is added as an Innovation Campus dot with horizon framing: DOE took possession of the 26-building former Camp George West section just south of NLR's main campus in January 2023 and is renovating it as an NLR-managed commercialization park, the planned home of NLR's Innovation and Entrepreneurship Center and the Net Zero World Action Center (sources: nlr.gov 2023 feature, NREL Medium, Maverick Observer). Pin approximate at 39.7345, -105.1685 (campus extent; pin welcome), verified inside the US-6 line. The Glo Park note now carries the pipeline: Glo Park sits between NLR's campus and STEP, and startups are intended to graduate from STEP into Glo Park. Second, the 7e one-dot-per-campus fold for NLR is relaxed to the 7f separate-buildings rule for flagship facilities: ESIF (megawatt-scale grid integration, 15 partner labs per NLR, the lab's HPC data center) and SERF (photovoltaics and basic energy sciences, the corridor's light-as-energy research anchor) get their own National Lab dots at OSM building centroids (39.74262, -105.17028 and 39.74176, -105.17310). RAIL (opened 2023, plastics upcycling, batteries, advanced energy materials) is named in the campus note but not separately marked pending an exact pin; the Research Support Facility stays folded (offices). The NIST campus stays one dot for now. Third, negative results from the same pass: CU Denver's Engineering, Design and Computing Building remains unverified (2022 sources targeted a 2024-25 completion; no source confirms it opened, and CU Denver's two project pages now redirect to a generic campus page), so it stays unmapped, same status as 7h. The Smart Futures Lab stays a named fold inside the CU Denver Building dot (an incubator is commercialization per 7k, and it shares the campus building, so no separate dot under one-dot-per-building). CSU Spur and the Labriola Innovation Hub stay off (no photonics-thesis tie: Spur is food, water, and animal health; Labriola's lasers are shop cutters). Counts: Transit 6, National Lab 8, University Lab 7, Government Hall 5, Innovation Campus 5, University Campus 4, Fabrication Facility 2. Roster: 37 markers.

## Revision 7m (2026-07-05): Beck Venture Center added; commercialization sweep

Beck Venture Center added as an Innovation Campus dot (per Paul): Colorado School of Mines' startup incubator and accelerator at 1700 Washington Ave at 17th St, Golden, opened April 2023, 31,000 sq ft, 57 startups incubating at its one-year mark (OSM building centroid 39.75089, -105.21758; sources: ventures.mines.edu, Mines newsroom). A corridor-wide sweep for other university or state-backed commercialization buildings found two facilities that fold into existing dots under the one-dot-per-building rule rather than getting their own: CU Denver's Smart Futures Lab (smart-city startup incubator and accelerator, EDA grant funded, inside the CU Denver Building) and NLR's Innovation and Entrepreneurship Center (runs the Wells Fargo IN2 energy incubator, on the South Table Mountain campus); both are now named in those dots' popup notes, per the 7e fold-audit convention. Considered and not added: CSU Spur (state-funded CSU System campus at the National Western Center, but food, water, and animal health, off the photonics focus, and east of the I-25 line), Innosphere Ventures' Denver location at 1245 Champa St (independent nonprofit incubator, not university or state-backed), MSU Denver's Classroom to Career Hub (career services, not commercialization, and under construction), and CU Boulder's Embark and Ascent programs (programs of Venture Partners, not buildings). Pending decision: the Labriola Innovation Hub at Mines (1318 Maple St, opened Feb 9 2024; $19.4M per Tradeline and the Mines newsroom, about 37,000 sq ft per the project architect, with the general contractor citing 35,000; university-backed and a dedicated building, but makerspaces and student innovation rather than startup incubation). Counts: Innovation Campus 4. Roster: 34 markers.

## Revision 7l (2026-07-05): Venture Partners reclassified; campus dots re-anchored to flagship buildings

Two changes per Paul. First, Venture Partners at CU Boulder is not a CU Boulder campus asset: it is the University of Colorado's commercialization arm, serving the Boulder, Colorado Springs, and Denver campuses (Anschutz biosciences work with CU Innovations; source: colorado.edu/venturepartners). Its dot is reclassified from University Campus to Innovation Campus (commercialization, the same logic that put COQI there in 7k); the pin stays at 4845 Pearl East Circle and it remains decision-included. Second, this retires the 7g tech-transfer-office anchoring convention. The new convention: every University Campus dot anchors at the school's flagship or historic administrative building. CU Boulder gets a campus dot back, at Old Main (1876, 1600 Pleasant St, the pre-7g anchor coordinate, well inside the Broadway line). Mines (Guggenheim Hall) and CU Denver (CU Denver Building) already conform and are unchanged. MSU Denver moves back from the AES Building to the Jordan Student Success Building, 890 Auraria Pkwy (OSM building centroid 39.74573, -105.00762). The AES Building stays on the map as a University Lab dot under the LAB-or-FAB test (named lab: the Advanced Manufacturing Sciences Institute), the same treatment as IRISS and the CoorsTek Center in 7g. Counts: Transit 6, National Lab 6, University Lab 7, Government Hall 5, University Campus 4, Innovation Campus 3, Fabrication Facility 2. Roster: 33 markers.

## Revision 7k (2026-07-05): legend consolidated to seven two-word categories

The legend dropped from nine rows to seven, per cartographic practice (few, functionally grouped categories; singletons merged) and a two-word naming rule with no slashes or ampersands. The seven: Government Hall (State Capitol merged with the city halls; the Capitol keeps its gold ring as a per-dot accent), Transit Station, University Campus, National Lab, University Lab, Fabrication Facility (renamed from Fab / cleanroom), and Innovation Campus (renamed from Industry lab, state-backed; COQI moved in from University Lab, since an incubator is commercialization, not a lab). The gray "Nearby, outside the line" row removed; near-miss sites are decision-included in category colors with the disclosure in each popup. Counts: Transit 6, National Lab 6, University Lab 6, Government Hall 5, University Campus 4, Innovation Campus 2, Fabrication Facility 2. Roster: 31 markers.

## Revision 7j (2026-07-05): Westminster demoted to greater ring

Westminster City Hall, Westminster Station, and the WESTMINSTER city label removed (per Paul). Rationale: no labs, fabs, or universities are marked there, so city-level treatment overstated it; Westminster reads like Broomfield or Lafayette (greater ring), not like the three corners (Boulder, Golden, Denver) or Arvada (Quantum Commons, near NLR Flatirons). This supersedes the over-100k city-hall rule from Revision 7c: the rule is now corridor-tier cities with marked photonics assets, which admits Boulder, Golden, Denver, and Arvada only. The B Line and the proposed CoCo transfer at Westminster remain facts of the transit network but are no longer marked. Roster: 31 markers, four city labels.

## Revision 7i (2026-07-05): NQN merged into the SEEL dot

NQN is not a freestanding building: CU describes it as a roughly 3,600 sq ft addition, per CU, expanding the footprint of the SEEL building on its east side, at the same 4001 Discovery Dr address. Under the one-dot-per-building rule the separate NQN dot is removed and the fab dot is renamed "SEEL: COSINC Nanofab + NQN," with the note carrying both the operating cleanroom (COSINC) and the horizon expansion (NQN, completion expected 2028-29). Roster: 33 markers.

## Revision 7h (2026-07-05): Fab / cleanroom category; Auraria lab sweep

Fabs now carry their own teal color, distinct from the green university labs. Three dots reclassified: SEEL / COSINC Nanofab (the operating CU cleanroom is the building's headline asset), the National Quantum Nanofab (under development, 2028-29), and Quantum Commons (whose headline asset is the photonic-integrated-circuit fab in build-out). The NIST Boulder Microfabrication Facility stays inside the NIST campus dot (same site, one dot per campus), and the CoorsTek Center stays a green lab (cleanroom in the basement, noted). Legend updated in the HTML.

Auraria sweep: no additional operating research lab or fab buildings found around CU Denver or MSU Denver. CU Denver's engineering college is spread across seven buildings with no dedicated lab building; its planned Engineering, Design and Computing Building (Larimer and Speer) was announced in 2022 with a 2024-25 target, but no current source confirms it opened, so it is not mapped pending verification. The Auraria Science Building is shared teaching labs (CU Denver, MSU Denver, CCD) and fails the research-lab test. Roster: 34 markers.

## Revision 7g (2026-07-05): tech transfer anchors, the LAB-or-FAB test, Mines labs, Regis removed

Two conventions adopted per Paul. University Campus dots now anchor at each school's tech transfer office where one exists. And a University Lab dot requires a named LAB or FAB inside the building; buildings without one stay folded into notes, and universities without research labs come off the map entirely (same logic as community colleges).

Effects. CU Boulder's campus dot moved from Old Main to Venture Partners at CU Boulder (formerly the Technology Transfer Office), 4845 Pearl East Circle, Suite 300, exact pin from Paul (40.02170, -105.24073); it sits about 400 m east of the Foothills Pkwy line near COQI and is decision-included. Mines needed no move: its Research and Technology Transfer office is Guggenheim Hall Suite 314, inside the existing anchor. CU Denver needed no move: CityCenter, its innovation portal, is at the 14th and Lawrence corner of the existing anchor. MSU Denver moved from JSSB to the Aerospace and Engineering Sciences Building, 1449 7th St (OSM footprint 39.74507, -105.00871), which houses the Advanced Manufacturing Sciences Institute labs; York Space Systems' satellite production floor there is private and not separately marked. Regis removed: teaching institution, no research labs found.

New University Lab dots. IRISS / Smead Aerospace labs, 3775 Discovery Dr (georeferenced building centroid): IRISS remote sensing is the photonics tie, with BioServe, CCAR, RECUV, and AMReC also in the building. Mines Quantum Engineering labs in the CoorsTek Center, 1523 Illinois St: Class 1000 cleanroom (CK040) and qubit work in the basement (address-anchored, pin welcome). Colorado Fuel Cell Center, 1310 Maple St: solid oxide fuel cell and hydrogen research feeding the campus grid (address-anchored, pin welcome). Sources: quantum.mines.edu facilities, physics.mines.edu facilities, minesnewsroom.com, cfcc.mines.edu, msudenver.edu AMSI pages, colorado.edu aerospace pages, research.mines.edu. Roster: 34 markers.

## Revision 7f (2026-07-05): East Campus dots snapped to buildings; SEEC split from SEEL

Paul's aerial screenshot showed the three East Campus dots landing on roads and lawns instead of buildings. The screenshot was georeferenced from the three known dot coordinates (affine fit; validated by the right edge computing to the Foothills Pkwy line at lng -105.2405), and the dots were moved to building centroids read off the aerial. LASP Space Science Building moved to 40.00943,-105.24692 (matches LASP's published location). SEEL moved to the lab building at Colorado Ave and Foothills Pkwy (40.00874,-105.24134). NQN moved to that building's east side (40.00872,-105.24074), about 25 m inside the Foothills line. SEEC (the main community building of the 4001 Discovery Dr complex, housing RASEI, CIRES, INSTAAR, ATOC) split into its own dot at 40.00982,-105.24170 under the rule adopted this revision: facilities sharing one building share one dot with the contents in the note; separate buildings on the same campus get separate dots. Roster: 32 markers.

## Revision 7e (2026-07-05): fold audit; COSINC and the NIST BMF named

A sweep of every marker note for facilities buried inside cluster language. Two operating fab-class facilities were present only as anonymous phrases and are now named explicitly. COSINC (Colorado Shared Instrumentation in Nanofabrication and Characterization) is CU's shared ISO 5/6 nanofab cleanroom inside the SEEL building at 4001 Discovery Dr, the operating facility NQN will expand. The NIST Boulder Microfabrication Facility is an operating 18,000 sq ft ISO 5 cleanroom per NIST with integrated-photonics tooling at 325 Broadway. Both live inside buildings or campuses that already carry a dot, so they are named in those dots' notes rather than given duplicate dots. Still deliberately folded under the one-dot-per-campus rule: NLR South Table Mountain sub-facilities, LASP's Space Technology Research Center and Smead Aerospace on East Campus, and the Mines quantum engineering program. Sources: colorado.edu COSINC and shared-instrumentation pages; nist.gov BMF pages.

## Revision 7d (2026-07-05): SEEL and NQN broken out; state vs municipal civic split

The civic layer now distinguishes the State Capitol (navy, gold ring) from the five municipal halls (navy, white ring). SEEL (Sustainability, Energy and Environment Laboratory, 4001 Discovery Dr, CU East Campus) gets its own university-lab dot instead of living inside the East Campus cluster note. The National Quantum Nanofab (NQN) is now mapped: its site is confirmed as a roughly 3,600 sq ft expansion on the east side of the SEEL building at Colorado Ave and Foothills Pkwy, adjacent to CU's COSINC cleanroom, completion expected 2028-29; labeled a horizon item per the guardrails, not operating today. Both sit about 230-280 m inside the Foothills line. Source: CU Boulder NQN facility pages and COSINC announcement (Sept 2025). Roster: 31 markers.

## Revision 7c (2026-07-05): civic layer completed

City halls added for the core four (Denver City & County Building; Boulder Municipal Building, which sits directly on the Broadway boundary line; Golden City Hall; Arvada City Hall) plus the Colorado State Capitol. Westminster City Hall added by decision (per Paul): the rule adopted is corridor-tier cities over 100k, which admits Arvada (~124k) and Westminster (~116k, host of Westminster Station; hall about 560 m east of the US-36 line). Ring halls left off: Broomfield, Louisville, Lafayette, Longmont (tier cities under 100k or without marked assets), and Superior and Wheat Ridge (inside the line territorially but not corridor-tier cities). ARVADA and WESTMINSTER added to the city name labels. Populations per 2020 Census. Roster: 29 markers, five city labels.

## Revision 7b (2026-07-05): capitols and Glo Park pin

Added a Capitol / civic category (navy): the Colorado State Capitol (200 E Colfax; two blocks east of the Broadway line, counted as a corridor site (the seventh decision-included site)) and the Denver City & County Building (1437 Bannock; inside). Civic Center Park thus straddles the corridor's eastern edge, with city hall inside and the statehouse just out. Glo Park moved to the open state parcel immediately south-southwest of NLR's South Table Mountain campus across Denver West Pkwy, located per Paul. Roster: 25 markers.

## Revision 7a (2026-07-05): final pins and scope decisions (per Paul)

Quantum Commons moved to its exact mapped pin, (39.86143, -105.20616), 18300 CO-72, Arvada; earlier aerial-derived placement was 1.9 km too far west. Glo Park placed directly across Denver West Parkway from NLR's South Table Mountain campus (per Paul; development parcel, no street address yet). University of Denver removed; CU Anschutz stays off. Station scope locked to hubs and termini (seven stations). Community colleges left off the campus layer. Final roster: 23 markers, counted by map layer: Transit Station 7, University Campus 5, National Lab 6, University Lab 3, state-backed industry 2 with six decision-included sites (NIST, NOAA, NCAR, Boulder Junction, Civic Center Station, COQI).

## Revision 7 (2026-07-05): exact-location pass

Every marker re-anchored to a sourced coordinate or street address. Exact (sourced) coordinates: all seven transit stations (RTD stop data / mapped station points), NIST Boulder and NOAA's Skaggs Center (federal campus points), NLR both campuses (lab's own GPS), NCAR Mesa Lab, and the Colorado Quantum Incubator (owner-provided map pin at 40.02005, -105.22131, Flatiron Park, east Boulder). Address-anchored (±50-100 m): campus flagship buildings: Old Main (CU Boulder, 1600 Pleasant St), CU Denver Building (1250 14th St), Guggenheim Hall (Mines, 1500 Illinois St), Jordan Student Success Building (MSU Denver, 890 Auraria Pkwy), Main Hall (Regis, 3333 Regis Blvd), University Hall (DU, 2197 S University Blvd), plus JILA (440 UCB), LASP Space Science Building (3665 Discovery Dr), and USGS/NEIC (1711 Illinois St). Still approximate, pending exact pins: Quantum Commons (aerial-derived) and Glo Park (development parcel, no street address yet).

The incubator's proper name is the Colorado Quantum Incubator (COQI); its pin sits about 1.9 km east of the Foothills line and it is counted as a corridor site by decision. NCAR added as a corridor institution with honest status: operating (about 830 staff) but under NSF restructuring review, per the NSF Dear Colleague Letter (Jan 2026) and reporting by Boulder Reporting Lab and Axios. Six decision-included sites total: NIST, NOAA, NCAR, Boulder Junction, Civic Center Station, COQI.

## Revision 6a (2026-07-05): Valmont reverted

The Valmont detour was reverted the same day: Boulder Junction at Depot Square sits immediately north of Pearl Parkway, so it gets the same treatment as NIST and NOAA, counted as a corridor site by decision while the line stays on Pearl St / Pearl Parkway to Foothills. Eight named roads: CO-93/Broadway, Pearl St / Pearl Pkwy, Foothills Pkwy (CO-157), US-36, I-25, Park Ave / Park Ave West, Broadway (Denver), 6th Ave / US-6. Four decision-included sites, all steps off the line: NIST, NOAA, Boulder Junction at Depot Square, and Civic Center Station (RTD's downtown Denver bus terminal, in the Broadway-Lincoln block about 50 m east of the Broadway line).

## Revision 6 (2026-07-05): corridor atlas: categories, Valmont, Glo Park (superseded by 6a on the boundary)

The marker model is now five distinct categories: transit station (white/orange), university campus (blue), national lab (gold), university lab (green), and industry lab / state-backed facility (purple); gray marks anything just outside the line. Private companies (Quantinuum, Infleqtion, Atom Computing, Xcimer) were removed to keep the layer to federally and state-funded assets.

Boundary: the Boulder box's north edge now runs Pearl St (Broadway to 28th), 28th St / US-36 north four blocks, Valmont Rd east to Foothills Pkwy, then Foothills south. Valmont's west end is at 28th Street (it does not reach Broadway), which is why Pearl remains the western approach. This brings Boulder Junction at Depot Square inside the line. Nine named roads total.

Corrections and additions: Quantum Commons moved north to the graded 70-acre parcel in the Candelas area (~39.861, -105.229; confirmed against aerial imagery after two wrong placements on the wrong CO-72 alignments). Added Glo Park (Global Energy Park), the Governor's energy research and commercialization campus on state land adjacent to NLR (NexCore ground lease; in development; marker approximate). Added transit stations: Boulder Junction at Depot Square (Flatiron Flyer today; designated Boulder stop of the proposed Colorado Connector "CoCo" train, which reached tentative BNSF agreements April 2026 and may go to voters November 2026), Westminster Station (B Line terminus, planned CoCo transfer), Olde Town Arvada (G Line). Sources: colorado.gov Governor's office and OEDIT releases on Glo Park; NexCore; CPR and Denverite on CoCo; nlr.gov; Elevate Quantum.

## Revision 5 (2026-07-05): Foothills extension, NIST/NOAA decision, industry layer

Boulder's east closure moved from 28th Street to Foothills Parkway (CO-157): the line now runs Pearl St east past 28th (Pearl Pkwy) to Foothills, then Foothills south to the US-36 merge at the Table Mesa interchange. This brings CU Boulder's East Campus inside the corridor (LASP, Smead Aerospace, SEEC, JSC Biotech) plus Infleqtion on Sterling Circle. Eight roads now: CO-93/Broadway, Pearl St, Foothills Pkwy (CO-157), US-36, I-25, Park Ave/Park Ave West, Broadway (Denver), 6th Ave/US-6. The Baseline interchange on Foothills is bridged straight through, like other interchanges.

NIST Boulder and NOAA Boulder are now shown as corridor institutions (gold) by decision: their campus at 325 Broadway sits immediately west of the Broadway line with no practical road to loop them, and the corridor claims them. The boundary line itself stays on Broadway; the notes and popups disclose the exception.

Industry layer added (blue = inside, gray = outside): Quantinuum HQ (303 S Technology Ct, Interlocken, Broomfield, west of US-36, inside), Infleqtion (3030 Sterling Cir, Boulder, inside), Atom Computing (2500 55th St, Boulder, just east of the Foothills line, outside), Xcimer Energy (laser fusion, 10325 E 47th Ave, Denver, well east of the line, outside). All industry markers approximate to the address block. Sources: company sites and Colorado Photonics Industry Association member pages; Xcimer address per company news releases. Lightwave Logic (Englewood) remains deliberately unmapped, consistent with the comparison-map roster.

## Institutions layer corrections, round 2 (2026-07-05)

NLR Flatirons Campus moved to the lab's own published GPS point, 39°54'50.2"N 105°12'48.6"W (39.9139, -105.2135), address 19001 W 119th Ave, Arvada; the previous marker used a Wikipedia centroid about 1.8 km too far west, nearly on CO-93. Quantum Commons moved onto CO-72's actual alignment at roughly (39.8455, -105.2055), matching the mapped pin for 18300 CO-72 between the CO-93 junction and Indiana St; the highway's real line through Candelas runs near 39.846, not where earlier estimates put it. Both markers remain flagged approximate for campus extent. Source: nlr.gov Flatirons Campus visitor page and campus map PDF.

## Institutions layer corrections (2026-07-05)

The Quantum Commons marker was first placed on W 72nd Ave; CO-72's actual alignment through west Arvada runs through the Candelas area, and the 18300 block puts the site near (39.853, -105.182), just south of Rocky Flats. Marker moved (still flagged approximate). Added the Quantum Incubator at Flatiron Park (5555 Central Ave, east Boulder; CU Boulder / CSU / Mines / Elevate Quantum, launched January 2025; outside the line). The LASP marker note now names what CU Boulder's East Campus holds: LASP's Space Science Building and Space Technology Research Center, the Smead Aerospace Engineering Sciences building, SEEC, and the Jennie Smoly Caruthers Biotechnology Building (BioFrontiers). CU Boulder also won a $20M award from NSF (June 2024), per CU Boulder Today, for a National Quantum Nanofab facility to be built on campus; not mapped until its site is confirmed. Sources: CU Boulder Today (Jan 15, 2025 incubator story; June 2024 nanofab story), Elevate Quantum, Colorado Sun.

## Institutions layer (added 2026-07-05)

Markers for national labs, universities, and research facilities, in two honest classes: inside the corridor line (gold) and nearby but outside it (gray). Coordinates are approximate campus centroids; the Quantum Commons marker is placed from its street address and flagged approximate.

Inside the line: NLR South Table Mountain campus, Golden (National Laboratory of the Rockies, formerly NREL; DOE renamed it 2025-12-01); NLR Flatirons Campus along CO-93; JILA (NIST + CU, on the CU main campus); USGS Geologic Hazards Science Center / National Earthquake Information Center (Mines campus); Quantum Commons (Elevate Quantum), the 70-acre campus at 18300 CO-72 in Arvada on Mines-owned land, with an open-access quantum lab building and the corridor's photonic-integrated-circuit fab facility in build-out; Metropolitan State University of Denver (Auraria); Regis University. CU Boulder, CU Denver, and Mines were already marked.

Nearby, outside the line: NIST Boulder and NOAA's David Skaggs Research Center (both at 325 Broadway, about 250 m west of the Broadway line; NIST's operating photonic-chip cleanroom is here); NCAR Mesa Laboratory (about 2 km southwest); LASP / CU East Campus (just east of the 28th St line); University of Denver (about 6 km south). Deliberately omitted: CU Anschutz (Aurora, about 12 km east of the line) and private photonics/quantum companies, which belong to a separate roster (see the infographics README).

Sources: Elevate Quantum, elevatequantum.org/quantum-commons (address, campus program); DOE and NLR press releases on the December 2025 renaming (energy.gov, nlr.gov); Wikipedia, "National Laboratory of the Rockies"; institution campus locations from OpenStreetMap/Wikipedia. Status framing follows 02_substance/corridor_facts_and_sources.md guardrails: NIST cleanroom operating today; Quantum Commons fab in build-out, not at volume; NLR is "formerly NREL" on first reference.

## Revision 4 (2026-07-04): Pearl on its real alignment, full Park Ave

Three fixes from review. (1) Pearl St had been drawn as one straight chord from Broadway to 28th; downtown Boulder's grid is rotated and Pearl actually climbs northeast, meeting 28th at 40.0222, so the chord cut across blocks. Pearl is now traced on its real alignment from 16th to 28th, with only the Broadway-to-16th stretch (the pedestrian mall) drawn straight on Pearl's own line. (2) The Denver wrap now stays on I-25 south to the Park Avenue interchange and follows Park Avenue's full length (the north section along Globeville, then Park Avenue West over the yards, continuing as 22nd Street to Broadway); the earlier version joined Park Ave partway down via a ramp. (3) Removed the remaining kinks: a diagonal shortcut at the 6th & Broadway corner in Denver (now a proper corner), a jog on I-25 at 58th Ave, and a leftover step on Broadway near Boulder High.

## Revision 3 (2026-07-04): cleaned traces, Park Ave West wrap

Fixes after review. The rendered line had fragments of streets that were not part of the named roads: a detour off Broadway between Baseline and downtown Boulder (a routing waypoint had pulled the trace onto a parallel street), a sawtooth on the turnpike in Westminster (transcription errors in a hand-copied encoded polyline; replaced with plainly copied coordinates), an interchange spike at 6th & Wadsworth, and a staircase through LoDo one-way streets on the 20th St wrap. The Denver wrap now uses Park Avenue West (I-25 exit 213, continuing as 22nd Street through LoDo) to Broadway, which is one continuous diagonal with no staircase. Boulder closes along the Pearl Street line, drawn straight on Pearl's own alignment (its downtown blocks are the pedestrian mall); Walnut was rejected because the station building sits on the north side of Walnut. For clarity: 28th Street and US-36 are one road through Boulder; the turnpike becomes 28th Street.

Roads (seven): CO-93/Broadway, Pearl St, 28th St / US-36, I-25, Park Ave West, Broadway (Denver), 6th Ave / US-6. Margins: Walnut station ~100 m (Broadway) and ~150 m (Pearl); Union Station ~770 m; JeffCo Gov't Center–Golden station ~60 m.

## Revision 2 (2026-07-04): tightened fit

The first six-road loop left large empty margins: about 3.5 km of north Boulder above the Walnut station, and 5 km of east Denver between downtown and Colorado Blvd. It is replaced by a seven-road loop that hugs the six places the way US-6 already hugs Golden's:

1. CO-93, continuing as Broadway (west edge, Golden to Boulder)
2. Pearl Street (Boulder closure, one block north of the Walnut station; crosses the pedestrian mall as a straight segment)
3. US-36 (28th Street, then the turnpike to I-25)
4. I-25 (turnpike merge south to the 20th Street exit)
5. 20th Street (past the northeast side of Union Station and Coors Field)
6. Broadway, Denver (20th south to 6th Avenue)
7. 6th Avenue / US-6 (west through Lakewood to Golden, ending at CO-93)

Trade-off: one more road than the minimum six-road loop (which used I-70 and Colorado Blvd for the Denver wrap). New margins: Union Station ~460 m, CU Denver ~660 m to 1.4 km, Downtown Boulder Station ~130 m (from Broadway) and ~190 m (from Pearl). The one remaining loose area is the strip along I-25 between the US-36 merge and 20th Street; that is the only road connection back south from the turnpike's end.

## What changed

The boundary was redrawn so the corridor contains six required places:

| Place | Coordinates used | Margin inside |
|---|---|---|
| CU Boulder (Old Main) | 40.00915, -105.27210 | ~825 m |
| Downtown Boulder Station (14th & Walnut) | 40.01715, -105.27820 | ~127 m |
| Denver Union Station | 39.75285, -105.00007 | ~2.7 km |
| CU Denver (Auraria campus) | 39.74560, -105.00500 | ~1.9 km |
| Colorado School of Mines (Guggenheim Hall) | 39.75080, -105.22250 | ~411 m |
| Jefferson County Government Center–Golden Station | 39.72639, -105.20111 | ~62 m |

The old boundary failed three of these: its Denver closure ran along I-25, which passes west of Union Station and the Auraria campus, and its Boulder closure ran south of the Walnut bus station.

"Golden's bus station equivalent" is taken to be Jefferson County Government Center–Golden Station, the western terminus of the RTD W Line and the hub for the Golden FlexRide bus service (Golden has no downtown bus station). Its platform sits about 60 m north of the US-6 centerline, so it is inside the line, but tightly. Source: Wikipedia, "Jefferson County Government Center–Golden station" (39.72639 N, 105.20111 W). A nice property: Union Station and this station are the two ends of the W Line, so the corridor now contains an entire rail line.

## The six roads

The loop uses the minimum set of roads we could find that closes around all six places:

1. **CO-93, continuing as Broadway** (west edge): Golden to north Boulder. CO-93 officially ends at US-36 in south Boulder; Broadway carries the same line north through downtown.
2. **US-36** (northeast edge): from the Broadway junction in north Boulder, down 28th Street, then the Denver-Boulder Turnpike to I-25.
3. **I-25** (link): US-36 merge south to the I-70 interchange.
4. **I-70** (north Denver edge): I-25 east to Colorado Blvd (exit 276).
5. **Colorado Blvd** (east edge): I-70 south to 6th Ave. This stretch is Colorado State Highway 2.
6. **6th Avenue / US-6** (south edge): Colorado Blvd west through Denver and Lakewood to Golden, ending at CO-93. East of I-25 this is Denver's 6th Avenue; the US-6 designation leaves 6th Avenue at I-25.

Why not fewer: Union Station forces the east closure to run east of downtown (I-25 alone passes west of it), which costs the I-70 + Colorado Blvd pair; Boulder needs both Broadway and 28th Street to box the downtown station and campus; the south and west edges are single roads already.

## Tracing method

Road centerlines were traced from OpenStreetMap via the OSRM public router (router.project-osrm.org), then spliced and verified programmatically (point-in-polygon plus distance-to-boundary for all six places, tested against 12 probe points). Two short straight stitches, each under 150 m, close gaps the router would not drive: at the US-36/Broadway junction in north Boulder and on 6th Avenue at Speer Blvd (one-way carriageway break). The HTML map uses a simplified ring (8 m tolerance); the GeoJSON/KML carry the full trace.

Correction (same day): the first published trace contained router artifacts that put fragments of streets outside the six roads into the line: a side-street tab at the Broadway splice in north Boulder, a jog off 6th Avenue onto the parallel one-way block near I-25, and a surface-street detour (58th Ave, Logan, 56th, Lincoln, Broadway) along the I-25 leg caused by a routing waypoint that snapped to a frontage street. All were removed by re-tracing those stretches against the eastbound 6th Avenue carriageway and verified I-25 mainline points; the ring was also checked for self-intersections (none remain).
