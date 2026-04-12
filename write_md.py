#!/usr/bin/env python

"""Generate a GitHub-flavored Markdown reference of all MathJax macros.

Reads macros_data.json (relative to this script) and writes a .md file
organized by extension, with description, literal LaTeX source, and either
inline math or block math for each macro (depending on the math_type arg).
"""

import argparse
import json
import sys
import traceback
from pathlib import Path

###############################################################################
# Core functions
###############################################################################

SCRIPT_DIR = Path(__file__).parent
DEFAULT_INPUT = SCRIPT_DIR / "macros_data.json"
DEFAULT_OUTPUT_STEM = "mathjax_macro_samples"


def _heading_name(name: str) -> str:
    """Wrap macro name in a backtick code span for safe use in a heading."""
    # If the name itself contains a backtick, use double backticks.
    if "`" in name:
        return f"`` {name} ``"
    return f"`{name}`"


def _render_macro(macro: dict, math_type: str) -> list[str]:
    """Return lines of markdown for a single macro entry."""
    lines = []
    name = macro["name"]
    lines.append(f"### {_heading_name(name)}")
    lines.append("")

    description = macro.get("description") or ""
    if description:
        lines.append(description)
        lines.append("")

    if macro.get("reserved_symbol"):
        lines.append("*Reserved LaTeX character.*")
        lines.append("")

    example = macro.get("example_expression") or ""
    if example:
        lines.append(f"- **Literal:** `{example}`")
        if math_type == "inline":
            lines.append(f"- **Inline:** ${example}$")
        else:
            lines.append("- **Block:**")
            lines.append("")
            lines.append("  ```math")
            lines.append(f"  {example}")
            lines.append("  ```")
        lines.append("")

    return lines


def _group_by_extension(macros: list[dict]) -> dict[str, list[dict]]:
    """Preserve input order of both extensions and macros within each."""
    groups: dict[str, list[dict]] = {}
    for macro in macros:
        ext = macro.get("extension") or ""
        groups.setdefault(ext, []).append(macro)
    return groups


def generate_md(macros: list[dict], math_type: str) -> str:
    lines = ["# MathJax Macro Samples", ""]

    for ext, group in _group_by_extension(macros).items():
        heading = ext if ext else "(unknown extension)"
        lines.append(f"## {heading}")
        lines.append("")
        for macro in group:
            lines.extend(_render_macro(macro, math_type))

    return "\n".join(lines) + "\n"


###############################################################################
# CLI
###############################################################################


def get_parser():
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "math_type",
        choices=["inline", "block"],
        help="Whether to render inline math or block math",
    )
    parser.add_argument(
        "--input",
        "-i",
        default=str(DEFAULT_INPUT),
        help="Path to macros_data.json",
    )
    parser.add_argument(
        "--output",
        "-o",
        default=None,
        help=(
            "Output .md file path (use - for stdout);"
            f" defaults to {DEFAULT_OUTPUT_STEM}_<math_type>.md"
        ),
    )
    return parser


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    parser = get_parser()
    args = parser.parse_args(argv)

    output = args.output
    if output is None:
        output = str(SCRIPT_DIR / f"{DEFAULT_OUTPUT_STEM}_{args.math_type}.md")

    try:
        macros = json.loads(Path(args.input).read_text())
        md = generate_md(macros, args.math_type)
        if output == "-":
            sys.stdout.write(md)
        else:
            Path(output).write_text(md)
    except Exception:  # pylint: disable=broad-except
        traceback.print_exc()
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
