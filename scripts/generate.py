from pathlib import Path
from html import escape
import json
import urllib.request
import os
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1] / "assets"
ROOT.mkdir(exist_ok=True)


def svg(name, h, body):
    (ROOT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="900" height="{h}" '
        f'viewBox="0 0 900 {h}" role="img">'
        f'<title>{name}</title>'
        f'<rect width="900" height="{h}" '
        f'rx="18" fill="#080d16"/>'
        f'<rect x="1" y="1" width="898" '
        f'height="{h-2}" rx="17" '
        f'fill="none" stroke="#334155"/>'
        f'{body}</svg>'
    )


def t(x, y, s, size=20, color="#e2e8f0", weight=400):
    return (
        f'<text x="{x}" y="{y}" '
        f'font-family="Arial,sans-serif" '
        f'font-size="{size}" '
        f'font-weight="{weight}" '
        f'fill="{color}">'
        f'{escape(str(s))}</text>'
    )


def card(x, y, w, h):
    return (
        f'<rect x="{x}" y="{y}" '
        f'width="{w}" height="{h}" '
        f'rx="12" fill="#101c2c" '
        f'stroke="#263b50"/>'
    )


def static():

    # ==========================================
    # HERO BANNER
    # ==========================================

    grid = "".join(
        f'<path d="M{x} 0V240" '
        f'stroke="#1c3044" opacity=".4"/>'
        for x in range(30, 900, 30)
    )

    svg(
        "hero",
        240,
        grid
        + t(
            35, 43,
            "AI ENGINEER OS  /  PROFILE",
            15, "#42d8ed", 700
        )
        + t(
            35, 105,
            "Mohammad Zaid",
            48, weight=700
        )
        + t(
            35, 147,
            "GenAI Architect & AI Engineer",
            26, "#42d8ed"
        )
        + t(
            35, 185,
            "Reliable agents. Scalable systems. Measurable impact.",
            20
        )
        + t(
            35, 218,
            "AGENTIC AI  /  RAG  /  CLOUD  /  LLMOPS",
            13, "#94a3b8"
        )
    )

    # ==========================================
    # PROFESSIONAL IMPACT
    # ==========================================

    svg(
        "impact",
        125,
        "".join(
            card(x, 12, 280, 101)
            + t(x + 18, 59, v, 34, "#42d8ed", 700)
            + t(x + 18, 88, l, 15)
            for x, v, l in [
                (15, "5.7+", "Years of experience"),
                (310, "60%", "Documentation overhead reduction"),
                (605, "80%+", "Design system compliance"),
            ]
        )
    )

    # ==========================================
    # ENGINEERING EXPERTISE
    # ==========================================

    svg(
        "expertise",
        220,
        "".join(
            card(x, y, 425, 90)
            + t(x + 20, y + 35, a, 23, "#42d8ed", 700)
            + t(x + 20, y + 65, b, 17)
            for x, y, a, b in [
                (
                    15, 15,
                    "Generative AI",
                    "LLMs / RAG / fine-tuning"
                ),
                (
                    460, 15,
                    "Agentic systems",
                    "LangGraph / CrewAI / MCP"
                ),
                (
                    15, 115,
                    "Cloud & LLMOps",
                    "Azure / AWS / GCP"
                ),
                (
                    460, 115,
                    "AI infrastructure",
                    "Python / FastAPI / Docker"
                ),
            ]
        )
    )

    # ==========================================
    # AI ARCHITECTURE
    # ==========================================

    svg(
        "architecture",
        175,
        t(
            20, 32,
            "REFERENCE DESIGN  /  SAFE AUTOMATION",
            15, "#42d8ed", 700
        )
        + "".join(
            card(x, 53, 160, 68)
            + t(x + 10, 80, a, 17, weight=700)
            + t(x + 10, 103, b, 13, "#94a3b8")
            for x, a, b in [
                (15, "Intent", "Input & context"),
                (192, "Reasoning", "LLM + retrieval"),
                (369, "Policy", "Risk & validation"),
                (546, "Execution", "Authorized tools"),
                (723, "Evaluation", "Audit & feedback"),
            ]
        )
        + "".join(
            t(x, 93, "›", 24, "#42d8ed")
            for x in [178, 355, 532, 709]
        )
        + t(
            20, 151,
            "Human approval for high-risk actions  /  "
            "bounded loops  /  observability",
            16
        )
    )


# ==============================================
# LIVE GITHUB ANALYTICS
# ==============================================

def analytics():

    repos = []
    page = 1

    while True:

        req = urllib.request.Request(
            f"https://api.github.com/users/"
            f"mohd98zaid/repos?per_page=100&page={page}",
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "profile-dashboard",
                **(
                    {
                        "Authorization":
                            "Bearer " + os.environ["GITHUB_TOKEN"]
                    }
                    if os.getenv("GITHUB_TOKEN")
                    else {}
                ),
            },
        )

        with urllib.request.urlopen(req, timeout=30) as response:
            batch = json.load(response)

        repos.extend(batch)

        if len(batch) < 100:
            break

        page += 1

    # Exclude private and forked repositories.

    repos = [
        r for r in repos
        if not r["private"] and not r["fork"]
    ]

    svg(
        "analytics",
        150,
        "".join(
            card(x, 12, 280, 100)
            + t(x + 18, 58, v, 32, "#42d8ed", 700)
            + t(x + 18, 87, l, 16)
            for x, v, l in [
                (
                    15,
                    len(repos),
                    "Public original repositories"
                ),
                (
                    310,
                    sum(r["stargazers_count"] for r in repos),
                    "Stars on original repositories"
                ),
                (
                    605,
                    sum(r["forks_count"] for r in repos),
                    "Forks of original repositories"
                ),
            ]
        )
        + t(
            20, 137,
            "Updated "
            + datetime.now(timezone.utc).strftime("%Y-%m-%d UTC"),
            13, "#94a3b8"
        )
    )


# ==============================================
# MAIN ENTRY POINT
# ==============================================

if __name__ == "__main__":

    static()

    if "--static" not in __import__("sys").argv:
        analytics()

    elif not (ROOT / "analytics.svg").exists():
        svg(
            "analytics",
            90,
            t(
                25, 52,
                "Public analytics will appear after the first workflow run.",
                22
            )
        )
