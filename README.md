# PH-Composer Brand Assets

Source of record for the PH-Composer Lift mark, crane splash illustration, wordmark lockups, SketchUp icon exports, web favicons, CSS brand tokens, and usage guidelines.

See [BRAND_USAGE.md](BRAND_USAGE.md) for clear space, minimum sizes, palette contrast rules, typography, and the trademark policy. Open [index.html](index.html) in a browser to inspect the static proof sheet at actual pixel sizes on `#ffffff` and `#f6f3ec` grounds.

## Layout

- `generator/lift_mark.py`: zero-dependency deterministic SVG generator for the Lift mark and crane illustration.
- `generator/export_kit.py`: exports SVGs, PNGs (`16` to `512` px), SketchUp vector icons (`SVG` + `PDF`), lockups, web favicons, and the `1200x630` social preview card.
- `tokens/brand.css`: shared web CSS custom properties.
- `assets/svg/`: canonical standalone SVGs (`lift`, `lift-plain`, `lift-sketchup`, `lift-sketchup-plain`, `lift-product`, `lift-product-plain`, `crane`).
- `assets/png/`: raster PNGs at `16`, `24`, `32`, `64`, `128`, `256`, and `512` px (`16` and `24` px use the windowless `plain` variant).
- `assets/sketchup/`: compiled toolbar vector icons (`lift-sketchup-plain.svg`, `lift-sketchup-plain.pdf`) and extension icon (`extension-icon-256.png`).
- `assets/lockups/`: horizontal and stacked wordmark lockups for the suite and PH-Composer for SketchUp.
- `assets/web/`: `favicon.svg`, `favicon.ico`, `apple-touch-icon.png`, and `social-preview.png`.

## Regenerating assets

Generate SVGs only (no external dependencies):

```bash
uv run generator/lift_mark.py assets/svg
```

Generate a custom product colour variant:

```bash
uv run generator/lift_mark.py /tmp/out --product-color '#23513a' --product-name custom
```

Export the full kit (requires `libcairo` on macOS via Homebrew):

```bash
DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib uv run generator/export_kit.py
```

Lint and format-check the generator:

```bash
ruff check generator/
ruff format --check generator/
```
