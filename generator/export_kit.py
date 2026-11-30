# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "cairosvg>=2.7.1",
#   "pillow>=10.4.0",
# ]
# ///
"""Export the complete PH-Composer brand asset kit from `lift_mark.py`.

Run from the repository root:
    DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib uv run generator/export_kit.py
"""

from __future__ import annotations

import io
import sys
from pathlib import Path

import cairosvg
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lift_mark  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"
SVG_DIR = ASSETS_DIR / "svg"
PNG_DIR = ASSETS_DIR / "png"
SKETCHUP_DIR = ASSETS_DIR / "sketchup"
LOCKUPS_DIR = ASSETS_DIR / "lockups"
WEB_DIR = ASSETS_DIR / "web"

PNG_SIZES = (16, 24, 32, 64, 128, 256, 512)
CRANE_PNG_SIZES = (64, 128, 256, 512)
PLAIN_MAX_PX = 24


def render_png_bytes(svg_text: str, width: int, height: int | None = None) -> bytes:
    """Rasterize SVG text to PNG bytes at exact pixel dimensions."""
    return cairosvg.svg2png(
        bytestring=svg_text.encode("utf-8"),
        output_width=width,
        output_height=height or width,
    )


def render_pdf_bytes(svg_text: str, width_pt: int = 24, height_pt: int = 24) -> bytes:
    """Convert SVG text to a vector PDF sized in points."""
    return cairosvg.svg2pdf(
        bytestring=svg_text.encode("utf-8"),
        output_width=width_pt,
        output_height=height_pt,
    )


def export_svgs() -> dict[str, tuple[str, str]]:
    """Generate and write all canonical SVGs."""
    SVG_DIR.mkdir(parents=True, exist_ok=True)
    variants = lift_mark.build_variants(lift_mark.DEFAULT_PRODUCTS)
    for name, (view_box, body) in variants.items():
        lift_mark.write_svg(SVG_DIR / f"{name}.svg", view_box, body)
    return variants


def export_pngs(variants: dict[str, tuple[str, str]]) -> None:
    """Export PNGs at every required size, using plain marks at 16 and 24 px (BR-D2)."""
    PNG_DIR.mkdir(parents=True, exist_ok=True)
    for base in ("lift", "lift-sketchup"):
        for size in PNG_SIZES:
            variant_key = f"{base}-plain" if size <= PLAIN_MAX_PX else base
            view_box, body = variants[variant_key]
            svg_text = lift_mark.format_svg(view_box, body, size=size)
            (PNG_DIR / f"{base}-{size}.png").write_bytes(
                render_png_bytes(svg_text, size)
            )

    crane_vb, crane_body = variants["crane"]
    for size in CRANE_PNG_SIZES:
        svg_text = lift_mark.format_svg(crane_vb, crane_body, size=size)
        (PNG_DIR / f"crane-{size}.png").write_bytes(render_png_bytes(svg_text, size))


def export_sketchup_icons(variants: dict[str, tuple[str, str]]) -> None:
    """Export SketchUp toolbar vector icons (SVG for Windows, PDF for macOS) and PNGs."""
    SKETCHUP_DIR.mkdir(parents=True, exist_ok=True)
    vb_green_plain, body_green_plain = variants["lift-plain"]
    green_svg = lift_mark.format_svg(vb_green_plain, body_green_plain, size=24)
    (SKETCHUP_DIR / "lift-plain.svg").write_text(green_svg, encoding="utf-8")
    (SKETCHUP_DIR / "lift-plain.pdf").write_bytes(render_pdf_bytes(green_svg, 24, 24))
    (SKETCHUP_DIR / "lift-24.png").write_bytes(render_png_bytes(green_svg, 24))
    (SKETCHUP_DIR / "lift-48.png").write_bytes(render_png_bytes(green_svg, 48))

    vb_plain, body_plain = variants["lift-sketchup-plain"]
    toolbar_svg = lift_mark.format_svg(vb_plain, body_plain, size=24)
    (SKETCHUP_DIR / "lift-sketchup-plain.svg").write_text(toolbar_svg, encoding="utf-8")
    (SKETCHUP_DIR / "lift-sketchup-plain.pdf").write_bytes(
        render_pdf_bytes(toolbar_svg, 24, 24)
    )
    (SKETCHUP_DIR / "lift-sketchup-24.png").write_bytes(
        render_png_bytes(toolbar_svg, 24)
    )
    (SKETCHUP_DIR / "lift-sketchup-48.png").write_bytes(
        render_png_bytes(toolbar_svg, 48)
    )

    vb_full, body_full = variants["lift"]
    ext_svg = lift_mark.format_svg(vb_full, body_full, size=256)
    (SKETCHUP_DIR / "extension-icon-256.png").write_bytes(
        render_png_bytes(ext_svg, 256)
    )


def lockup_horizontal_svg(
    mark_vb: str,
    mark_body: str,
    subtitle: str | None = None,
    subtitle_colour: str = "#b84a0c",
) -> str:
    """Horizontal lockup: Lift mark beside Figtree 700 wordmark."""
    if subtitle is None:
        return (
            '<svg xmlns="http://www.w3.org/2000/svg" width="320" height="80" viewBox="0 0 320 80">\n'
            f'  <svg x="4" y="4" width="72" height="72" viewBox="{mark_vb}">\n'
            f"{mark_body}\n"
            "  </svg>\n"
            '  <text x="88" y="51" fill="#33261d" font-family="Figtree, system-ui, -apple-system, sans-serif" '
            'font-size="32" font-weight="700" letter-spacing="-0.64">PH-Composer</text>\n'
            "</svg>\n"
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="320" height="80" viewBox="0 0 320 80">\n'
        f'  <svg x="4" y="4" width="72" height="72" viewBox="{mark_vb}">\n'
        f"{mark_body}\n"
        "  </svg>\n"
        '  <text x="88" y="42" fill="#33261d" font-family="Figtree, system-ui, -apple-system, sans-serif" '
        'font-size="28" font-weight="700" letter-spacing="-0.56">PH-Composer</text>\n'
        f'  <text x="89" y="62" fill="{subtitle_colour}" font-family="DM Mono, ui-monospace, monospace" '
        f'font-size="14" font-weight="500">{subtitle}</text>\n'
        "</svg>\n"
    )


def lockup_stacked_svg(
    mark_vb: str,
    mark_body: str,
    subtitle: str | None = None,
    subtitle_colour: str = "#b84a0c",
) -> str:
    """Stacked lockup: centred Lift mark above Figtree 700 wordmark."""
    height = 176 if subtitle is None else 196
    sub_el = (
        ""
        if subtitle is None
        else (
            f'  <text x="120" y="176" text-anchor="middle" fill="{subtitle_colour}" '
            'font-family="DM Mono, ui-monospace, monospace" font-size="14" font-weight="500">'
            f"{subtitle}</text>\n"
        )
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="240" height="{height}" viewBox="0 0 240 {height}">\n'
        f'  <svg x="64" y="8" width="112" height="112" viewBox="{mark_vb}">\n'
        f"{mark_body}\n"
        "  </svg>\n"
        '  <text x="120" y="152" text-anchor="middle" fill="#33261d" '
        'font-family="Figtree, system-ui, -apple-system, sans-serif" font-size="28" font-weight="700" '
        'letter-spacing="-0.56">PH-Composer</text>\n'
        f"{sub_el}"
        "</svg>\n"
    )


def export_lockups(variants: dict[str, tuple[str, str]]) -> None:
    """Export horizontal and stacked wordmark lockups for suite and SketchUp."""
    LOCKUPS_DIR.mkdir(parents=True, exist_ok=True)
    suite_vb, suite_body = variants["lift"]
    skp_vb, skp_body = variants["lift-sketchup"]

    (LOCKUPS_DIR / "lockup-suite-horizontal.svg").write_text(
        lockup_horizontal_svg(suite_vb, suite_body), encoding="utf-8"
    )
    (LOCKUPS_DIR / "lockup-suite-stacked.svg").write_text(
        lockup_stacked_svg(suite_vb, suite_body), encoding="utf-8"
    )
    (LOCKUPS_DIR / "lockup-sketchup-horizontal.svg").write_text(
        lockup_horizontal_svg(skp_vb, skp_body, subtitle="for SketchUp"),
        encoding="utf-8",
    )
    (LOCKUPS_DIR / "lockup-sketchup-stacked.svg").write_text(
        lockup_stacked_svg(skp_vb, skp_body, subtitle="for SketchUp"), encoding="utf-8"
    )


def export_web_assets(variants: dict[str, tuple[str, str]]) -> None:
    """Export favicons, apple-touch-icon, and 1200x630 social-preview card."""
    WEB_DIR.mkdir(parents=True, exist_ok=True)

    # favicon.svg uses the plain suite mark for crisp small rendering
    plain_vb, plain_body = variants["lift-plain"]
    full_vb, full_body = variants["lift"]
    (WEB_DIR / "favicon.svg").write_text(
        lift_mark.format_svg(plain_vb, plain_body, size=32), encoding="utf-8"
    )

    # favicon.ico: 16 and 24 use plain mark; 32 and 48 use full mark
    ico_frames: list[Image.Image] = []
    for size in (16, 24, 32, 48):
        vb, body = (
            (plain_vb, plain_body) if size <= PLAIN_MAX_PX else (full_vb, full_body)
        )
        png_bytes = render_png_bytes(lift_mark.format_svg(vb, body, size=size), size)
        ico_frames.append(Image.open(io.BytesIO(png_bytes)).convert("RGBA"))
    ico_frames[0].save(
        WEB_DIR / "favicon.ico",
        format="ICO",
        sizes=[(16, 16), (24, 24), (32, 32), (48, 48)],
        append_images=ico_frames[1:],
    )

    # apple-touch-icon.png: 180x180 on #f6f3ec tinted ground (BR-D15)
    touch_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="180" height="180" viewBox="0 0 180 180">\n'
        '  <rect width="180" height="180" fill="#f6f3ec"/>\n'
        f'  <svg x="22" y="22" width="136" height="136" viewBox="{full_vb}">\n'
        f"{full_body}\n"
        "  </svg>\n"
        "</svg>\n"
    )
    (WEB_DIR / "apple-touch-icon.png").write_bytes(
        render_png_bytes(touch_svg, 180, 180)
    )

    # social-preview.png: 1200x630 crane illustration + Figtree wordmark on #f6f3ec ground (BR-D15)
    crane_vb, crane_body = variants["crane"]
    social_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">\n'
        '  <rect width="1200" height="630" fill="#f6f3ec"/>\n'
        '  <rect x="0" y="618" width="1200" height="12" fill="#c68a4e"/>\n'
        f'  <svg x="670" y="60" width="490" height="490" viewBox="{crane_vb}">\n'
        f"{crane_body}\n"
        "  </svg>\n"
        '  <text x="84" y="250" fill="#33261d" font-family="Figtree, system-ui, -apple-system, sans-serif" '
        'font-size="76" font-weight="700" letter-spacing="-1.5">PH-Composer</text>\n'
        '  <text x="86" y="318" fill="#33261d" font-family="Figtree, system-ui, -apple-system, sans-serif" '
        'font-size="34" font-weight="500">Model passive buildings in SketchUp.</text>\n'
        '  <text x="86" y="388" fill="#5b5148" font-family="DM Mono, ui-monospace, monospace" '
        'font-size="20" font-weight="400">Open-source Phius modeling · SKP to HBJSON</text>\n'
        "</svg>\n"
    )
    (WEB_DIR / "social-preview.svg").write_text(social_svg, encoding="utf-8")
    (WEB_DIR / "social-preview.png").write_bytes(
        render_png_bytes(social_svg, 1200, 630)
    )


def main() -> None:
    """Run the full brand asset export."""
    variants = export_svgs()
    export_pngs(variants)
    export_sketchup_icons(variants)
    export_lockups(variants)
    export_web_assets(variants)


if __name__ == "__main__":
    main()
