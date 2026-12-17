"""Core: structural risk scores per bridge -> overall, level, inspection priority."""
FACTORS = ("corrosion", "cracks", "overload", "flood_exposure")
WEIGHTS = {"corrosion": 0.30, "cracks": 0.30, "overload": 0.20, "flood_exposure": 0.20}
ACTIONS = {
    "corrosion": ["repair_corrosion", "drainage"],
    "cracks": ["seal_cracks", "load_test"],
    "overload": ["restrict_loads", "load_test"],
    "flood_exposure": ["flood_plan", "drainage"],
}
DUE_DAYS = {"critical": 0, "high": 30, "moderate": 90, "low": 365}


def level(overall):
    if overall >= 7.5:
        return "critical"
    if overall >= 5.5:
        return "high"
    if overall >= 3.5:
        return "moderate"
    return "low"


def light(value):
    return "red" if value >= 7 else "amber" if value >= 4 else "green"


def overall(bridge):
    return round(sum(bridge[k] * WEIGHTS[k] for k in FACTORS), 2)


def demo_bridges():
    return [
        {"name": "Ponte Aurora", "corrosion": 8.5, "cracks": 7.9, "overload": 9.0, "flood_exposure": 6.5},
        {"name": "Ponte do Farol", "corrosion": 6.2, "cracks": 5.4, "overload": 7.1, "flood_exposure": 5.0},
        {"name": "Ponte Serra Azul", "corrosion": 7.4, "cracks": 8.1, "overload": 4.2, "flood_exposure": 3.8},
        {"name": "Ponte Jardim", "corrosion": 2.1, "cracks": 1.6, "overload": 3.0, "flood_exposure": 2.4},
        {"name": "Ponte do Porto", "corrosion": 5.8, "cracks": 6.6, "overload": 8.4, "flood_exposure": 7.7},
    ]


def assess(bridges):
    if not bridges:
        raise ValueError("no bridges")
    ranking = []
    for b in bridges:
        name = b.get("name")
        if not name:
            raise ValueError("bridge without name")
        for k in FACTORS:
            v = b.get(k)
            if not isinstance(v, (int, float)) or not 0 <= v <= 10:
                raise ValueError(f"{name}: {k} must be 0-10")
        ov = overall(b)
        lvl = level(ov)
        dominant = max(FACTORS, key=lambda k: b[k])
        actions = []
        if lvl == "critical":
            actions.append("close_and_inspect")
        for a in ACTIONS[dominant]:
            if a not in actions:
                actions.append(a)
        if lvl == "low":
            actions = ["routine_inspection", "drainage"]
        ranking.append({
            "name": name,
            **{k: float(b[k]) for k in FACTORS},
            "overall": ov, "level": lvl, "dominant": dominant,
            "inspect_within_days": DUE_DAYS[lvl], "actions": actions,
        })
    ranking.sort(key=lambda r: -r["overall"])
    return {
        "agent": "ara1078", "date": "2026-12-17", "count": len(ranking),
        "mean_overall": round(sum(r["overall"] for r in ranking) / len(ranking), 2),
        "critical": sum(1 for r in ranking if r["level"] == "critical"),
        "worst": ranking[0]["name"], "ranking": ranking,
    }


def chart_svg(bridges):
    """Overall-risk bars per bridge, deterministic byte-for-byte."""
    s = assess(bridges)
    colors = {"critical": "#ff5a5a", "high": "#ff8a5a", "moderate": "#facc15", "low": "#34d399"}
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" aria-label="Bridge structural risk by bridge">',
           '<rect width="880" height="460" fill="#1a0a0a"/><text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" fill="#fff0f0">ARA 1078 — Overall bridge risk (0-10)</text>']
    for i, r in enumerate(s["ranking"]):
        y = 86 + i * 64
        wdt = r["overall"] / 10.0 * 470.0
        out.append(f'<text x="40" y="{y + 22}" font-family="monospace" font-size="16" fill="#f5c6c6">{r["name"]}</text>')
        out.append(f'<rect x="250" y="{y}" width="{wdt:.1f}" height="34" rx="9" fill="{colors[r["level"]]}"/>')
        out.append(f'<text x="{262 + wdt:.1f}" y="{y + 22}" font-family="monospace" font-size="16" font-weight="700" fill="#ffffff">{r["overall"]:.2f} {r["level"]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
