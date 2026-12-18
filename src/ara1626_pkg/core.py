"""ARA 1626 — Brain and Senses Notebook: core analysis (standard library only)."""
import json

AGENT = "ara1626"
PORT = 16260
VERB = "review"
SCORE_UNIT = ""
FIELD_KEYS = ["strength", "sessions", "minutes"]
CLASS_NAMES = {
    "en": ["sharp", "warming up", "needs practice"],
    "pt": ["afiado", "aquecendo", "precisa praticar"],
    "es": ["afilado", "calentando", "necesita práctica"],
}
NAMES = {"en": "Brain and Senses Notebook", "pt": "Caderno do Cérebro e dos Sentidos", "es": "Cuaderno del Cerebro y los Sentidos"}


def score_of(v):
    v = list(v) + [1] * (4 - len(v))
    return v[0]*10


def class_index(score):
    if score >= 75:
        return 0
    if score >= 55:
        return 1
    return 2


def analyze(doc):
    items_in = (doc or {}).get("items")
    if not items_in:
        raise ValueError("no items")
    items = []
    for raw in items_in:
        name = str(raw.get("name") or "")
        if not name:
            raise ValueError("item without name")
        group = str(raw.get("group") or "general")
        values = []
        for k in FIELD_KEYS:
            try:
                values.append(float(raw[k]))
            except (KeyError, TypeError, ValueError):
                raise ValueError(f"item {name}: missing numeric field {k}")
        if VERB in ("cultures", "growth") and values[-1] == 0:
            raise ValueError(f"item {name}: days must be > 0")
        score = round(score_of(values), 2)
        items.append({"name": name, "group": group, "values": values,
                       "score": score, "class_index": class_index(score)})
    ordered = sorted(items, key=lambda i: i["score"], reverse=True)
    summary = {
        "count": len(items),
        "average": round(sum(i["score"] for i in items) / len(items), 2),
        "top": ordered[0]["name"], "top_score": ordered[0]["score"],
        "lowest": ordered[-1]["name"], "lowest_score": ordered[-1]["score"],
        "total_third": round(sum(i["values"][2] for i in items), 2),
        "groups": len({i["group"] for i in items}),
    }
    return {"items": items, "summary": summary, "input": doc}


DEMO_INPUT = json.loads("""{"items": [{"name": "Occipital lobe", "group": "vision", "strength": 8, "sessions": 12, "minutes": 20}, {"name": "Temporal lobe", "group": "hearing", "strength": 7, "sessions": 10, "minutes": 15}, {"name": "Parietal lobe", "group": "touch", "strength": 6, "sessions": 8, "minutes": 15}, {"name": "Insula", "group": "taste", "strength": 4, "sessions": 5, "minutes": 10}, {"name": "Olfactory bulb", "group": "smell", "strength": 5, "sessions": 6, "minutes": 10}, {"name": "Cerebellum", "group": "balance", "strength": 9, "sessions": 14, "minutes": 20}]}""")


def demo():
    return analyze(DEMO_INPUT)


def demo_text(lang="en"):
    if lang not in NAMES:
        lang = "en"
    res = demo()
    lines = [f"ARA 1626 — {NAMES[lang]} (demo, 2026-12-18)"]
    for it in res["items"]:
        lines.append(f"- {it['name']:<18} {it['score']:9.2f} {SCORE_UNIT:<5} {CLASS_NAMES[lang][it['class_index']]}")
    sm = res["summary"]
    lines.append(f"{sm['count']} entries · average {sm['average']:.2f} · top {sm['top']} · lowest {sm['lowest']}")
    return "\n".join(lines) + "\n"


def chart_svg():
    res = demo()
    mx = max([abs(i["score"]) for i in res["items"]] + [1])
    h = 90 + len(res["items"]) * 56
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="860" height="{h}" viewBox="0 0 860 {h}">',
           f'<rect width="860" height="{h}" fill="#0a1120"/>',
           '<text x="24" y="42" fill="#ffffff" font-size="24" font-weight="bold" font-family="sans-serif">ARA 1626 — Brain and Senses Notebook</text>',
           '<text x="560" y="42" fill="#fbbf24" font-size="17" font-family="sans-serif">Strength index</text>']
    for i, it in enumerate(res["items"]):
        wdt = max(8, abs(it["score"]) / mx * 520)
        y = 70 + i * 56
        color = "#fbbf24" if i % 2 == 0 else "#f472b6"
        out.append(f'<text x="24" y="{y+22}" fill="#dbe7ff" font-size="17" font-family="sans-serif">{it["name"]}</text>')
        out.append(f'<rect x="230" y="{y}" width="{wdt:.1f}" height="30" rx="15" fill="{color}"/>')
        out.append(f'<text x="{242+wdt:.0f}" y="{y+22}" fill="#ffffff" font-size="16" font-family="sans-serif">{it["score"]:.2f} {SCORE_UNIT}</text>')
    out.append("</svg>")
    return "".join(out) + "\n"
