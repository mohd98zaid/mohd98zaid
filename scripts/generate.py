from pathlib import Path
from html import escape
from collections import Counter
from datetime import datetime, timezone
import json, os, sys, urllib.request

ROOT = Path(__file__).resolve().parents[1] / 'assets'
ROOT.mkdir(exist_ok=True)

THEMES = {
    'dark': {
        'bg': '#0d1117', 'surface': '#161b22', 'fg': '#e6edf3',
        'muted': '#7d8590', 'accent': '#58a6ff', 'accent2': '#3fb950',
        'accent3': '#f78166', 'border': '#30363d', 'glow': '#1f6feb',
    },
    'light': {
        'bg': '#ffffff', 'surface': '#f6f8fa', 'fg': '#1f2328',
        'muted': '#656d76', 'accent': '#0969da', 'accent2': '#1a7f37',
        'accent3': '#cf222e', 'border': '#d0d7de', 'glow': '#0969da',
    },
}

PROJECTS = [
    ('RepoPilot', 'AI Dev Environment', 'LangGraph · Tree-sitter · SQLite FTS5', 'https://github.com/mohd98zaid/RepoPilot---AI-Developer-OS'),
    ('DataHunt Agent', 'Multi-Agent Research', 'Verification · Intent routing · SSRF blocking', 'https://github.com/mohd98zaid/DataHunt-Agent'),
    ('QuantDSS', 'Trading Decision System', 'Signal pipeline · Risk engine · Chaos-tested', 'https://github.com/mohd98zaid/QuantDSS'),
    ('FileForge', 'Browser-Native Toolkit', '185+ tools · WASM · ONNX · Zero upload', 'https://github.com/mohd98zaid/FileForge'),
]

AGENT_SYSTEMS = [
    ('Multi-Agent PR Review', 'LangGraph', '3 agents · LLM judge · conditional routing'),
    ('Legacy Code RE', 'Claude + RAG', 'AST parser · ~60% doc overhead cut'),
    ('Figma → React', 'MCP + Playwright', 'Claude + GPT · 80%+ compliance'),
    ('Code-Flow → Logic', 'LangChain', 'Diagram analysis · ~50% time saved'),
]


def render(theme):
    T = THEMES[theme]
    bg, surface, fg, muted = T['bg'], T['surface'], T['fg'], T['muted']
    accent, accent2, accent3 = T['accent'], T['accent2'], T['accent3']
    border, glow = T['border'], T['glow']

    def t(x, y, s, size=16, color=fg, weight=400, anchor='start'):
        return (
            f'<text x="{x}" y="{y}" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Noto Sans,Helvetica,Arial,sans-serif" '
            f'font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(str(s))}</text>'
        )

    def card(x, y, w, h, fill=surface):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{border}" stroke-width="1"/>'

    def pill(x, y, text, color=accent):
        tw = len(text) * 7.5 + 16
        return (
            f'<rect x="{x}" y="{y}" width="{tw}" height="24" rx="12" fill="{color}" opacity="0.15"/>'
            f'<text x="{x + tw/2}" y="{y + 16}" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" '
            f'font-size="12" font-weight="600" fill="{color}" text-anchor="middle">{escape(text)}</text>'
        )

    def save(name, h, body):
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{h}" '
            f'viewBox="0 0 900 {h}">'
            f'<defs>'
            f'<linearGradient id="glow-{theme}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0%" stop-color="{accent}" stop-opacity="0.1"/>'
            f'<stop offset="100%" stop-color="{accent2}" stop-opacity="0.05"/>'
            f'</linearGradient>'
            f'</defs>'
            f'<rect width="900" height="{h}" rx="16" fill="{bg}"/>'
            f'{body}</svg>'
        )
        (ROOT / f'{name}-{theme}.svg').write_text(svg, encoding='utf-8')

    # ══════════════════════════════════════════════════════════════
    # HERO — terminal / system monitor style
    # ══════════════════════════════════════════════════════════════
    hero_h = 200
    # animated network nodes in background
    nodes = [(720, 40), (800, 75), (680, 130), (830, 160), (760, 100), (850, 30), (690, 60), (780, 150)]
    net = ''.join(
        f'<line x1="760" y1="100" x2="{x}" y2="{y}" stroke="{accent}" stroke-width="1" opacity="0.15"/>'
        for x, y in nodes
    ) + ''.join(
        f'<circle cx="{x}" cy="{y}" r="4" fill="{accent}" opacity="0.6">'
        f'<animate attributeName="opacity" values="0.2;0.8;0.2" dur="{3+i*0.5}s" repeatCount="indefinite"/>'
        f'<animate attributeName="r" values="3;5;3" dur="{3+i*0.5}s" repeatCount="indefinite"/>'
        f'</circle>'
        for i, (x, y) in enumerate(nodes)
    )
    # terminal top bar
    dots = ''.join(
        f'<circle cx="{28 + i*20}" cy="20" r="6" fill="{c}"/>'
        for i, c in enumerate([accent3, '#e3b341', accent2])
    )
    # typing animation
    typing = (
        f'<text x="28" y="75" font-family="JetBrains Mono,Fira Code,monospace" font-size="14" fill="{muted}">'
        f'<tspan fill="{accent2}">$</tspan> whoami</text>'
        f'<text x="28" y="105" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" '
        f'font-size="36" font-weight="700" fill="{fg}">Mohammad Zaid'
        f'<animate attributeName="opacity" values="0;1" dur="0.5s" fill="freeze"/></text>'
        f'<text x="28" y="135" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" '
        f'font-size="18" font-weight="500" fill="{accent}">GenAI Architect  ·  AI Engineering Lead  ·  5.8+ yrs @ TCS</text>'
    )
    status_pills = (
        pill(28, 155, '● BUILDING AGENTS', accent2)
        + pill(188, 155, 'HEALTHCARE', accent)
        + pill(298, 155, 'BFSI', accent)
        + pill(358, 155, 'AVIATION', accent)
        + pill(448, 155, 'OPEN TO WORK', accent3)
    )
    save('hero', hero_h, card(8, 4, 884, hero_h - 8) + dots + net + typing + status_pills)

    # ══════════════════════════════════════════════════════════════
    # METRICS DASHBOARD — 4 stat cards
    # ══════════════════════════════════════════════════════════════
    metrics = [
        ('5.8+', 'YRS EXPERIENCE', accent),
        ('~60%', 'DOC OVERHEAD ↓', accent2),
        ('~50%', 'ANALYSIS TIME ↓', accent),
        ('80%+', 'DESIGN COMPLIANCE', accent2),
    ]
    mw = 208  # card width
    mg = 12   # gap
    metrics_body = ''
    for i, (val, label, col) in enumerate(metrics):
        x = 10 + i * (mw + mg)
        metrics_body += (
            card(x, 8, mw, 90)
            + f'<circle cx="{x + mw - 24}" cy="28" r="5" fill="{col}" opacity="0.3"/>'
            + f'<circle cx="{x + mw - 24}" cy="28" r="3" fill="{col}">'
            + f'<animate attributeName="opacity" values="0.5;1;0.5" dur="2s" repeatCount="indefinite"/>'
            + f'</circle>'
            + t(x + 18, 55, val, 32, col, 700)
            + t(x + 18, 78, label, 11, muted, 600)
        )
    save('metrics', 108, metrics_body)

    # ══════════════════════════════════════════════════════════════
    # AGENT SYSTEMS — what I've built (the agentic AI showcase)
    # ══════════════════════════════════════════════════════════════
    agent_body = (
        t(20, 28, '⚡', 18)
        + t(42, 28, 'PRODUCTION AGENT SYSTEMS', 13, accent, 700)
        + t(880, 28, 'SHIPPED @ TCS', 13, muted, 600, 'end')
    )
    for i, (name, stack, desc) in enumerate(AGENT_SYSTEMS):
        x = 10 + (i % 2) * 445
        y = 44 + (i // 2) * 95
        agent_body += (
            card(x, y, 430, 85)
            # status indicator dot
            + f'<circle cx="{x + 15}" cy="{y + 22}" r="4" fill="{accent2}">'
            + f'<animate attributeName="opacity" values="0.4;1;0.4" dur="3s" repeatCount="indefinite"/>'
            + f'</circle>'
            + t(x + 28, y + 26, name, 17, fg, 600)
            + pill(x + 15, y + 38, stack, accent)
            + t(x + 15, y + 72, desc, 13, muted)
        )
    save('agents', 240, agent_body)

    # ══════════════════════════════════════════════════════════════
    # PROJECT TILES — compact visual cards
    # ══════════════════════════════════════════════════════════════
    proj_body = (
        t(20, 28, '📂', 18)
        + t(44, 28, 'OPEN SOURCE PROJECTS', 13, accent, 700)
    )
    for i, (name, subtitle, tech, url) in enumerate(PROJECTS):
        x = 10 + (i % 2) * 445
        y = 44 + (i // 2) * 95
        proj_body += (
            card(x, y, 430, 85)
            + t(x + 18, y + 28, name, 19, fg, 700)
            + t(x + 18, y + 48, subtitle, 13, accent, 600)
            + t(x + 18, y + 72, tech, 12, muted)
            + t(x + 405, y + 28, '→', 20, accent, 700)
        )
    save('projects', 240, proj_body)

    # ══════════════════════════════════════════════════════════════
    # TECH RADAR — skill categories as a radar/grid
    # ══════════════════════════════════════════════════════════════
    categories = [
        ('🧠', 'LLMs & MODELS', ['OpenAI', 'Claude', 'Gemini', 'Azure OpenAI', 'Bedrock', 'Foundry'], accent),
        ('🔗', 'ORCHESTRATION', ['LangGraph', 'LangChain', 'CrewAI', 'AutoGen', 'MCP', 'LangSmith'], accent2),
        ('🗄️', 'RETRIEVAL & DATA', ['FAISS', 'Pinecone', 'Chroma', 'PostgreSQL', 'Redis', 'KDB+/q'], accent),
        ('☁️', 'CLOUD & INFRA', ['Azure AI', 'AWS', 'GCP', 'Docker', 'K8s', 'Terraform'], accent2),
    ]
    radar_body = (
        t(20, 28, '📡', 18)
        + t(44, 28, 'TECH RADAR', 13, accent, 700)
    )
    for ci, (icon, cat_name, items, col) in enumerate(categories):
        x = 10 + (ci % 2) * 445
        y = 44 + (ci // 2) * 115
        radar_body += (
            card(x, y, 430, 105)
            + t(x + 18, y + 24, icon + '  ' + cat_name, 13, col, 700)
        )
        # render items as mini pills
        px = x + 18
        for j, item in enumerate(items):
            tw = len(item) * 7 + 14
            py = y + 38 + (j // 3) * 30
            px_item = x + 18 + (j % 3) * 140
            radar_body += (
                f'<rect x="{px_item}" y="{py}" width="{tw}" height="22" rx="6" fill="{col}" opacity="0.1" stroke="{col}" stroke-width="0.5" stroke-opacity="0.3"/>'
                + t(px_item + tw / 2, py + 15, item, 11, col, 500, 'middle')
            )
    save('techradar', 280, radar_body)

    # ══════════════════════════════════════════════════════════════
    # ARCHITECTURE — system diagram style
    # ══════════════════════════════════════════════════════════════
    arch_h = 260
    arch_body = (
        t(20, 28, '🏗️', 18)
        + t(44, 28, 'AGENTIC AI ARCHITECTURE', 13, accent, 700)
        + t(880, 28, 'REFERENCE DESIGN', 13, muted, 600, 'end')
    )
    # Top layer: orchestrator
    arch_body += (
        card(300, 44, 300, 50)
        + f'<rect x="300" y="44" width="300" height="3" rx="1" fill="{accent}"/>'
        + t(450, 75, 'Orchestrator  ·  State + Planning', 14, fg, 600, 'middle')
    )
    # connector lines
    for dx in [150, 450, 750]:
        arch_body += f'<path d="M450 94 V110 L{dx} 125" fill="none" stroke="{border}" stroke-width="1.5" stroke-dasharray="4,3"/>'
    # Bottom layer agents
    agents_row = [
        (10, 'Retrieval Agent', 'RAG · FAISS · Embeddings', accent2),
        (310, 'Tool Agent', 'MCP · Execution · Validation', accent),
        (610, 'Review Agent', 'LLM Judge · Policy · Scoring', accent3),
    ]
    for ax, aname, adesc, acol in agents_row:
        arch_body += (
            card(ax, 128, 275, 55)
            + f'<rect x="{ax}" y="128" width="275" height="3" rx="1" fill="{acol}"/>'
            + t(ax + 15, 155, aname, 14, fg, 600)
            + t(ax + 15, 172, adesc, 11, muted)
        )
    # Bottom bar
    arch_body += (
        card(10, 200, 880, 40)
        + f'<rect x="10" y="200" width="880" height="3" rx="1" fill="{accent2}"/>'
        + t(450, 226, 'Deterministic Policy Gates  ·  Human-in-the-Loop  ·  Audit Trail  ·  Structured Output Validation', 12, muted, 500, 'middle')
    )
    save('architecture', arch_h, arch_body)

    # ══════════════════════════════════════════════════════════════
    # ANALYTICS (live GitHub data)
    # ══════════════════════════════════════════════════════════════
    if DATA is None:
        if not (ROOT / f'analytics-{theme}.svg').exists():
            save('analytics', 90, t(25, 52, 'Analytics will appear after the first workflow run.', 18, muted))
    else:
        repos = DATA
        langs = Counter(r['language'] for r in repos if r.get('language'))
        recent = sorted(repos, key=lambda r: r.get('pushed_at') or '', reverse=True)[:5]
        body = (
            t(20, 28, '📊', 18)
            + t(44, 28, 'ENGINEERING ACTIVITY', 13, accent, 700)
            + t(880, 28, datetime.now(timezone.utc).strftime('UPDATED %Y-%m-%d'), 11, muted, 500, 'end')
        )
        # stat cards
        body += (
            card(10, 44, 200, 65) + t(28, 76, len(repos), 28, accent, 700) + t(28, 96, 'PUBLIC REPOS', 11, muted, 600)
            + card(220, 44, 200, 65) + t(238, 76, len(langs), 28, accent2, 700) + t(238, 96, 'LANGUAGES', 11, muted, 600)
        )
        # language bars
        body += t(460, 64, 'TOP LANGUAGES', 12, muted, 600)
        max_n = max(langs.values()) if langs else 1
        for i, (lang, n) in enumerate(langs.most_common(5)):
            y = 80 + i * 24
            bw = max(4, 180 * n / max_n)
            body += (
                t(460, y + 14, lang, 12, fg) + t(840, y + 14, str(n), 12, muted, 500, 'end')
                + f'<rect x="560" y="{y + 2}" width="{bw}" height="14" rx="4" fill="{accent}" opacity="0.7"/>'
            )
        # recent repos
        body += t(20, 132, 'RECENTLY PUSHED', 12, muted, 600)
        for i, r in enumerate(recent):
            y = 148 + i * 26
            body += (
                card(10, y, 870, 22)
                + t(22, y + 16, r['name'][:40], 12, fg, 500)
                + t(860, y + 16, (r.get('pushed_at') or '')[:10], 11, muted, 400, 'end')
            )
        save('analytics', 285, body)


def fetch():
    out = []
    page = 1
    while True:
        headers = {'Accept': 'application/vnd.github+json', 'User-Agent': 'AI-Engineer-OS'}
        if os.getenv('GITHUB_TOKEN'):
            headers['Authorization'] = 'Bearer ' + os.environ['GITHUB_TOKEN']
        req = urllib.request.Request(
            f'https://api.github.com/users/mohd98zaid/repos?per_page=100&page={page}',
            headers=headers,
        )
        with urllib.request.urlopen(req, timeout=30) as res:
            batch = json.load(res)
        out.extend(r for r in batch if not r['private'] and not r['fork'])
        if len(batch) < 100:
            return out
        page += 1


DATA = None if '--static' in sys.argv else fetch()
for theme in THEMES:
    render(theme)
