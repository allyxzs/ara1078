import argparse, json, sys
from .core import assess, chart_svg, demo_bridges
from .server import serve

TITLES = {"en": "ARA 1078 — Bridge Guardian (demo, 2026-12-17)",
          "pt": "ARA 1078 — Guardião de Pontes (demo, 2026-12-17)",
          "es": "ARA 1078 — Guardián de Puentes (demo, 2026-12-17)"}


def show(summary, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for r in summary["ranking"]:
        print(f"- {r['name']:<18} overall {r['overall']:>5.2f} {r['level']:<8} "
              f"corrosion {r['corrosion']:.1f} cracks {r['cracks']:.1f} "
              f"overload {r['overload']:.1f} flood {r['flood_exposure']:.1f} "
              f"-> inspect in {r['inspect_within_days']}d: {', '.join(r['actions'])}")
    print(f"{summary['count']} bridges · mean overall {summary['mean_overall']:.2f} · "
          f"{summary['critical']} critical · worst {summary['worst']}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1078 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1078")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "assess", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(assess(demo_bridges()), a.lang)
        return 0
    if a.cmd == "assess":
        if not a.arg:
            print("usage: ara1078 assess exemplo/pontes.json", file=sys.stderr)
            return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(assess(data["bridges"]), a.lang)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_bridges()))
        print("wrote", out)
        return 0
    if a.cmd == "serve":
        serve()
        return 0
    return 2
