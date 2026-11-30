# PH-Composer Brand Usage Guidelines

This document defines how to use the PH-Composer name, Lift mark, colour palette, and typography across web pages, documentation, and product interfaces.

## 1. The Lift mark

The PH-Composer mark is an isometric stack of pale blocks on a deep-maple slab, with one coloured block held above its place.

- **Suite and default SketchUp mark (`lift.svg`)**: green lifted block (`#b8d430`). Use for the PH-Composer suite, PH-Composer for SketchUp (the flagship product), web pages, and shared documentation.
- **Alternate orange product variant (`lift-sketchup.svg`)**: orange lifted block (`#f2691e`), retained in the kit for product-differentiated lockups when sibling products ship.
- **Small sizes (24 px and below)**: always use the windowless `plain` variant (`lift-plain.svg` or `lift-sketchup-plain.svg`). Do not scale the windowed mark down to 16 px or 24 px.
- **Splash illustration (`crane.svg`)**: tower crane holding the green block. Use for hero sections, splash screens, social cards, and documentation covers.

### Clear space and minimum sizes

- **Clear space**: keep a minimum margin equal to 25% of the mark's width on all four sides, free of text, borders, or other graphics.
- **Minimum sizes**:
  - `plain` mark (no windows): `16 px` digital minimum (`24 px` standard SketchUp toolbar size).
  - Full mark (with windows): `32 px` digital minimum.
  - Horizontal wordmark lockup: `160 px` wide minimum.
  - Stacked wordmark lockup: `120 px` wide minimum.

### Tinted ground rule on pure white

The mark's white blocks stay as drawn (`#f6f3ec` base with shaded faces). Whenever the mark sits on a pure `#ffffff` web page, place it on a warm tinted ground (`#f6f3ec`) or inside a subtly framed card (`1px solid #d8d2c6`) so the top faces remain legible.

## 2. Colour palette

### Core brand palette

| Name | Hex | Role |
| --- | --- | --- |
| White | `#f6f3ec` | Blocks, warm page tint, tinted mark ground |
| Maple | `#d9a66b` | Blocks, warm accents |
| Deep maple | `#c68a4e` | Slab, rules, dividers |
| Green | `#b8d430` | Suite lifted block, bright brand accent |
| Orange | `#f2691e` | Crane illustration, SketchUp product lifted block |
| Espresso | `#33261d` | Primary text, dark grounds, in-app structural chrome |

### Accessible orange for text and buttons

Do not put dark text on orange or white text on `#f2691e` at button size.

| Role | Foreground | Background |
| --- | --- | --- |
| Primary web button | `#ffffff` | `#c8500e` (hover `#ad440b`) |
| Orange text / product label on light ground | `#b84a0c` | `#ffffff` or `#f6f3ec` |
| Mark and crane illustration | `#f2691e` | `#f6f3ec` or `#33261d` |

### Brand separation

PH-Composer is independent of Phius and independent of PH-Tools. Do not introduce Phius teal or navy, and do not introduce PH-Tools teal, magenta, or the Outfit typeface.

## 3. Typography

- **Web, documentation, and tutorials**: **Figtree** (weight 700 for headlines and the `PH-Composer` wordmark; 400 and 500 for body copy) paired with **DM Mono** (weight 400 and 500 for product sub-labels, code, and metadata). Self-host font files on public web properties rather than loading them from third-party CDNs at runtime.
- **In-app SketchUp panels**: keep the operating system's native sans-serif font stack so the panel reads as part of SketchUp. Do not bundle Figtree into the SketchUp extension panel.

## 4. Name and trademark policy

PH-Composer source code in public repositories is licensed under `AGPL-3.0-or-later` (see each repository's `LICENSE` file for exact terms).

The **PH-Composer** name and the **Lift** mark are reserved for official PH-Composer releases:

- **Forks and modified distributions** must choose a distinct name and icon so users are not confused about what is an official release.
- **Third-party extensions, library providers, and exporters** may use accurate nominative phrasing such as `"for PH-Composer"` or `"compatible with PH-Composer"` to describe interoperability, without implying official endorsement.
- **Do not** alter the mark's proportions, recolour non-lifted blocks, or combine the mark with other logos.
