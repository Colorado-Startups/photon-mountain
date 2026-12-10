import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { photonMountainRegion } from "../data/regions";

// Synced corridor loop metrics live in data/cs-regions.json; keep /map/ cards and road list bound to it,
// while the boundary toggle stays tied to the drawn 8-road poster/live trace until the polygon is re-cut.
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

  it("labels the boundary toggle for the drawn trace count rather than the synced list", () => {
    expect(boundaryLabel).toContain("{drawnTraceRoads} roads");
    expect(boundaryLabel).not.toContain("{roads.length} roads");
  });
});
