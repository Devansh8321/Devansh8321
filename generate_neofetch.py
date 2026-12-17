#!/usr/bin/env python3
"""Generate neofetch-style SVG cards (dark_mode.svg & light_mode.svg).

Left side: ASCII robot art. Right side: profile info.

ASCII robot art: "Medium" robot from inkmeascii.com (https://inkmeascii.com/ascii-art/robot/),
converted from OpenMoji artwork (CC BY-SA 4.0).

To go back to the hand-drawn agent or portrait versions, check out earlier commits
of this file, dark_mode.svg, and light_mode.svg (e.g. 9ae6784 for the hand-drawn agent,
123a976 for the portrait).
"""

import html
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

# ---------------------------------------------------------------------------
# ASCII art: robot with antenna (inkmeascii.com "Medium", OpenMoji CC BY-SA 4.0).
# ---------------------------------------------------------------------------
ROBOT_ART = r"""
                           :=+++-
                           -@-:=@-
                -=+++++++++#%++*%*++++++++=-
              -#*=-::::::::::::::::::::::-=*#-
             +@-                            -@+
            -@-                              -@-
            =@:     :-==-          :===:     :@=
        :=++*@:    :#+--#+        =%=-+%-    :@*++=:
        =@-:+@:    -@=:-#*        +@-:=@-    :@+:-@=
        +%  =@:     :=++=:         -+++-     :@=  %+
        +@: =@:                              :@= :@+
        +@  =@:       ::::::::::::::::       :@=  @+
        =@=-*@:    :=**#*+*#*+*#*+*#*+*=:    :@*-=@=
         :==+@:   :#*:=@::-@-::@=::@+::*#:   :@+==:
            =@:   :@+ =@: -@- :@=  %+  +@:   :@=
          : =@:    -***@++*@*++@*++@#+**-    :@= :
            -@-      :-:---:---:---:--:      -@-
             +@-                            -@+
              -#*=-::::::::::::::::::::::-=*#-
                -=++++++++++++++++++++++++=-
"""

ATTRIBUTION = "ASCII robot: inkmeascii.com (OpenMoji artwork, CC BY-SA 4.0)"


def robot_lines() -> list[str]:
    lines = ROBOT_ART.split("\n")
    # Drop leading/trailing blank lines from the triple-quoted string
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return lines


def make_row(key: str, value: str, total_width: int = 58) -> tuple[str, str, str]:
    """Return (key, dots, value) padded to total_width."""
    prefix_len = 2 + len(key) + 2  # ". " + key + ": "
    dots_len = max(2, total_width - prefix_len - len(value) - 1)
    return key, "." * dots_len, value


CHAR_W = 7.8    # approx advance width of 13px monospace glyph
LINE_H = 18.5   # SVG line height


def build_svg(ascii_lines: list[str] | None, mode: str = "dark") -> str:
    if mode == "dark":
        bg = "#161b22"
        border = "#30363d"
        text = "#c9d1d9"
        ascii_color = "#c9d1d9"
        key_color = "#ffa657"
        val_color = "#a5d6ff"
        dot_color = "#484f58"
        header_color = "#c9d1d9"
        accent_green = "#3fb950"
    else:
        bg = "#f6f8fa"
        border = "#d0d7de"
        text = "#24292f"
        ascii_color = "#24292f"
        key_color = "#953800"
        val_color = "#0a3069"
        dot_color = "#8c959f"
        header_color = "#24292f"
        accent_green = "#1a7f37"

    info_lines: list[tuple[str, ...]] = [
        ("header", "devansh@artwani", "-" * 42),
        ("kv", *make_row("OS", "macOS, Linux (Ubuntu)")),
        ("kv", *make_row("Host", "University of Alberta · Noah's Ark Lab")),
        ("kv", *make_row("Kernel", "Software Engineering & ML Systems")),
        ("kv", *make_row("IDE", "Cursor, VS Code, Neovim")),
        ("blank",),
        ("kv", *make_row("Languages.Code", "Python, C/C++, Java, TypeScript, SQL")),
        ("kv", *make_row("Stack.ML", "PyTorch, Ray, vLLM, Slurm")),
        ("kv", *make_row("Stack.Infra", "Kubernetes, Docker, BuildKit, Linux")),
        ("blank",),
        ("kv", *make_row("Focus.Research", "Distributed Systems, LLM Post-Training")),
        ("kv", *make_row("Focus.Systems", "Backend APIs, Cloud, GPU Clusters")),
        ("blank",),
        ("section", "Contact", "-" * 48),
        ("kv", *make_row("Email", "artwani@ualberta.ca")),
        ("kv", *make_row("LinkedIn", "devansh-artwani")),
        ("kv", *make_row("GitHub", "Devansh8321")),
        ("blank",),
        ("section", "GitHub", "-" * 49),
        ("kv", *make_row("Public Repos", "15")),
        ("kv", *make_row("Featured", "OPD · SkillGraph · Fuzzy Control")),
        ("kv", *make_row("Status", "Always down to chat code & ML systems")),
    ]

    start_y = 36
    ascii_x = 22
    ascii_svg_parts = []
    if ascii_lines:
        svg_w = 985
        svg_h = 540
        ascii_cols = max(len(line) for line in ascii_lines)
        info_x = round(ascii_x + ascii_cols * CHAR_W + 28)
        for i, line in enumerate(ascii_lines):
            y = start_y + i * LINE_H
            ascii_svg_parts.append(
                f'<tspan x="{ascii_x}" y="{y:.1f}" xml:space="preserve">{html.escape(line)}</tspan>'
            )
    else:
        # Info-only card (no ASCII art)
        svg_w = 620
        svg_h = 470
        start_y = 24
        info_x = 28

    info_svg_parts = []
    info_start_y = start_y + 12
    for i, item in enumerate(info_lines):
        y = info_start_y + i * LINE_H
        kind = item[0]
        if kind == "blank":
            info_svg_parts.append(f'<tspan x="{info_x}" y="{y:.1f}" class="dot">.</tspan>')
        elif kind == "header":
            _, title, dashes = item
            info_svg_parts.append(
                f'<tspan x="{info_x}" y="{y:.1f}" class="hdr">{html.escape(title)} </tspan>'
                f'<tspan class="dot">{dashes}</tspan>'
            )
        elif kind == "section":
            _, title, dashes = item
            info_svg_parts.append(
                f'<tspan x="{info_x}" y="{y:.1f}" class="dot">- </tspan>'
                f'<tspan class="hdr">{html.escape(title)} </tspan>'
                f'<tspan class="dot">{dashes}</tspan>'
            )
        elif kind == "kv":
            _, key, dots, val = item
            val_class = "green" if key == "Status" else "val"
            info_svg_parts.append(
                f'<tspan x="{info_x}" y="{y:.1f}" class="dot">. </tspan>'
                f'<tspan class="key">{html.escape(key)}:</tspan>'
                f'<tspan class="dot"> {dots} </tspan>'
                f'<tspan class="{val_class}">{html.escape(val)}</tspan>'
            )

    return f"""<?xml version="1.0" encoding="utf-8"?>
<svg xmlns="http://www.w3.org/2000/svg" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, 'Liberation Mono', 'Courier New', monospace" width="{svg_w}px" height="{svg_h}px" viewBox="0 0 {svg_w} {svg_h}" font-size="14px">
  <style>
    .bg {{ fill: {bg}; stroke: {border}; stroke-width: 1px; }}
    .ascii {{ fill: {ascii_color}; font-size: 13px; }}
    .hdr {{ fill: {header_color}; font-weight: 600; }}
    .key {{ fill: {key_color}; }}
    .val {{ fill: {val_color}; }}
    .dot {{ fill: {dot_color}; }}
    .green {{ fill: {accent_green}; }}
  </style>
  <rect x="0.5" y="0.5" width="{svg_w - 1}" height="{svg_h - 1}" rx="15" class="bg"/>
  <text class="ascii" xml:space="preserve">
    {"".join(ascii_svg_parts)}
  </text>
  <text fill="{text}" xml:space="preserve">
    {"".join(info_svg_parts)}
  </text>
</svg>
"""


def main() -> None:
    lines = robot_lines()
    art_w = max(len(line) for line in lines)
    art = [line.ljust(art_w) for line in lines]
    (OUT_DIR / "dark_mode.svg").write_text(build_svg(art, "dark"), encoding="utf-8")
    (OUT_DIR / "light_mode.svg").write_text(build_svg(art, "light"), encoding="utf-8")
    # Info-only cards (no ASCII art), for placement under the intro paragraph
    (OUT_DIR / "info_dark.svg").write_text(build_svg(None, "dark"), encoding="utf-8")
    (OUT_DIR / "info_light.svg").write_text(build_svg(None, "light"), encoding="utf-8")
    print(f"ASCII art: {art_w} cols x {len(art)} rows")
    print("Generated dark_mode.svg, light_mode.svg, info_dark.svg, info_light.svg")


if __name__ == "__main__":
    main()
