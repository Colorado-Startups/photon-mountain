import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { photonMountainRegion } from "../data/regions";

// Synced corridor loop metrics and drawn boundary polygon live in data/cs-regions.json and
// 03_deliverables/maps/photon_mountain_corridor.geojson; keep /map/ cards, road list, and toggle synced.
const page = readFileSync(new URL("../pages/map/index.astro", import.meta.url), "utf8");
const geo = photonMountainRegion.geography;

const cards = page.slice(page.indexOf('class="figs"')).split("</ul>")[0];
const boundaryLabel = page.slice(page.indexOf("data-boundary")).split("</label>")[0];

describe("the corridor map page figures", () => {
  it("reads the headline cards from the synced loop", () => {
    expect(cards).toContain("{geo.areaSqMi}");
    expect(cards).toContain("{geo.spanMi}");
    expect(cards).toContain("{geo.vsSiliconValley}");
    expect(cards).not.toContain("170");
    expect(cards).not.toContain("1.79");
  });

  it("lists the synced loop roads without hardcoding or fixing a minimum above eight", () => {
    expect(page).toContain("const roads = geo.roads");
    expect(page).not.toMatch(/const roads = \[/);
    expect(geo.roads.length).toBeGreaterThan(0);
    expect(page).toContain("{roads.length} roads draw the Colorado Startups loop");
  });

  it("labels the boundary toggle from the synced road list", () => {
    expect(boundaryLabel).toContain("{roads.length} roads");
    expect(page).not.toContain("drawnTraceRoads");
  });
});
