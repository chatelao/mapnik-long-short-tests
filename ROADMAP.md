# Roadmap: Mapnik Fallback Name Rendering Test

This roadmap outlines the steps to verify the idea of using dual symbolizers in Mapnik to provide a fallback name (short name) when the primary name (long name) cannot be rendered due to space constraints.

## Task 1: Data Preparation
Create a `data.geojson` file containing GeoJSON LineString features. Each feature will have:
- `name_long`: The primary, longer name.
- `name_short`: The secondary, shorter fallback name.
We will include lines of varying lengths to test the threshold where the long name might be dropped.

## Task 2: Styling
Create a `style.xml` Mapnik stylesheet. This stylesheet will implement the logic:
- A first `TextSymbolizer` for `name_long` with `allow-overlap="false"`.
- A second `TextSymbolizer` for `name_short` with `allow-overlap="false"`.
In Mapnik, symbolizers in the same rule are rendered in sequence. If `allow-overlap` is false, later symbolizers will only be rendered if they don't overlap with previously rendered symbolizers.

## Task 3: Rendering Script
Develop a `render.py` Python script that:
- Loads the `style.xml` and `data.geojson`.
- Renders the map to a static PNG image (`output.png`).
- Sets appropriate map dimensions and zoom to demonstrate the effect.

## Task 4: CI/CD Integration
Configure a GitHub Action workflow in `.github/workflows/render.yml` that:
- Runs on every push.
- Installs necessary dependencies (`python3-mapnik`, `libmapnik-dev`, etc.).
- Executes `render.py`.
- Uploads `output.png` and any intermediate assets as downloadable artifacts.

## Task 5: Verification
Review the generated `output.png` to confirm:
- Longer roads show `name_long`.
- Shorter roads (where `name_long` doesn't fit) show `name_short`.
- If neither fits, no label is shown.
