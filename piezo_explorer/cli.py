"""Command-line interface for piezo blower feasibility explorer."""
import argparse
import json
from .model import estimate
from .server import build_standalone_html, serve


def main():
    parser = argparse.ArgumentParser(description="Illustrative piezo blower feasibility explorer.")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--html", metavar="FILE", help="Write a standalone HTML dashboard instead of serving")
    parser.add_argument("--estimate", action="store_true", help="Print numerical estimates as JSON")
    for name, default in [
        ("pressure", 10),
        ("flow", 60),
        ("blocked-pressure", 18),
        ("free-flow", 6),
        ("efficiency", 20),
        ("auxiliary", 1),
        ("battery", 80),
        ("usable", 85),
        ("hours", 8),
    ]:
        parser.add_argument("--" + name, type=float, default=default)
    parser.add_argument("--modules", type=int, default=20)
    args = parser.parse_args()

    if args.estimate and args.html:
        parser.error("Use either --estimate or --html, not both.")

    if args.estimate:
        try:
            result = estimate(
                **{
                    name: getattr(args, name)
                    for name in (
                        "pressure", "flow", "blocked_pressure", "free_flow",
                        "modules", "efficiency", "auxiliary", "battery", "usable", "hours",
                    )
                }
            )
        except ValueError as exc:
            parser.error(str(exc))
        print(json.dumps(result, indent=2))
        return

    if args.html:
        try:
            html = build_standalone_html()
            with open(args.html, "w", encoding="utf-8") as file:
                file.write(html)
        except OSError as exc:
            parser.error(f"Failed to write HTML file: {exc}")
        return

    serve(port=args.port)
