from pathlib import Path
from html import escape
from collections import Counter
from datetime import datetime, timezone
import json, os, sys, urllib.request

ROOT = Path(__file__).resolve().parents[1] / 'assets'
ROOT.mkdir(exist_ok=True)

PROJECTS = [
    ('RepoPilot', 'AI dev environment', 'LangGraph · Tree-sitter · evidence-backed code intel'),
    ('DataHunt Agent', 'Multi-agent research', 'Intent routing · field-level verification · SSRF blocking'),
    ('QuantDSS', 'Trading decision support', 'Signal pipeline · risk engine · chaos-tested infra'),
    ('FileForge', 'Browser-native toolkit', '185+ file tools · WASM · ONNX · zero upload'),
    ('Figma → React', 'Design-to-code pipeline', 'Claude + GPT · MCP · Playwright · 80%+ compliance'),
    ('LangGraph PR Review', 'Multi-agent code review', '3-agent graph · LLM judge · conditional routing'),
]

THEMES = {
    'dark': ('#0b1220', '#142034', '#e8f1ff', '#a8b8cf', '#56e1e9', '#293d55'),
    'light': ('#f1f5fa', '#ffffff', '#17283e', '#465a73', '#007c89', '#cbd8e6'),
}

EXPERIENCE = [
    ('TCS', 'GenAI Architect & Team Lead', 'Apr 2021 – Present', '5.8+ yrs'),
    ('Healthcare', 'LLM · RAG · Agentic systems', 'Sept 2023 – Present', 'Lead'),
    ('BFSI', 'Trade surveillance · KDB+/q', 'Mar 2022 – Aug 2023', 'IC'),
    ('Aviation', 'SQL ETL · database optimisation', 'Apr 2021 – Mar 2022', 'IC'),
]

DOMAINS = [
    ('Healthcare', 'GenAI Architect & Team Lead building LLM, RAG and agentic systems'),
    ('BFSI / Capital Markets', 'Real-time trade surveillance under FCA, MAR, DFSA & CBUAE'),
    ('Aviation', 'Database management, optimisation and SQL ETL pipelines'),
]


def render(theme):
    bg, surface, fg, muted, accent, border = THEMES[theme]

    def t(x, y, s, size=20, color=fg, weight=400):
        return (
            f'<text x="{x}" y="{y}" '
            f'font-family="system-ui,Arial,sans-serif" font-size="{size}" '
            f'font-weight="{weight}" fill="{color}">{escape(str(s))}</text>'
        )

    def card(x, y, w, h):
        return (
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" '
            f'rx="16" fill="{surface}" stroke="{border}"/>'
        )

    def save(name, h, body):
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{h}" '
            f'viewBox="0 0 900 {h}"><title>{name}</title>'
            f'<rect width="900" height="{h}" rx="20" fill="{bg}"/>'
            f'{body}</svg>'
        )
        (ROOT / f'{name}-{theme}.svg').write_text(svg, encoding='utf-8')

    # ── Hero banner ──
    nodes = [(710, 55), (810, 90), (690, 155), (835, 190), (760, 120), (850, 35)]
    network = ''.join(
        f'<path d="M760 120 L{x} {y}" stroke="{accent}" opacity=".35"/>'
        for x, y in nodes
    ) + ''.join(
        f'<circle cx="{x}" cy="{y}" r="6" fill="{accent}">'
        f'<animate attributeName="opacity" values=".4;1;.4" dur="4s" repeatCount="indefinite"/>'
        f'</circle>'
        for x, y in nodes
    )
    save('hero', 240, (
        network
        + t(32, 40, 'GENAI ARCHITECT  /  AI ENGINEERING LEAD  /  TCS', 15, accent, 700)
        + t(32, 105, 'Mohammad Zaid', 48, fg, 700)
        + t(32, 148, 'GenAI Architect &amp; AI Engineer  ·  5.8+ Years', 26, accent, 600)
        + t(32, 188, 'Production agents. Scalable AI systems. Measurable impact.', 23)
        + t(32, 216, 'HEALTHCARE  ·  BFSI  ·  AVIATION  |  ENGINEERING INTELLIGENCE', 13, muted)
    ))

    # ── Impact metrics ──
    save('impact', 135, ''.join(
        card(x, 12, 208, 111)
        + t(x + 16, 65, v, 36, accent, 700)
        + t(x + 16, 94, l, 14, muted)
        for x, v, l in [
            (8, '5.8+', 'Years of experience'),
            (228, '~60%', 'Doc overhead cut'),
            (448, '~50%', 'Analysis time saved'),
            (668, '80%+', 'Design compliance'),
        ]
    ))

    # ── Core expertise ──
    skills = [
        ('01', 'Generative AI &amp; LLMs', 'LangChain · LangGraph · LangSmith · RAG · Fine-tuning'),
        ('02', 'Agentic &amp; Multi-Agent AI', 'LangGraph · CrewAI · AutoGen · MCP · Prompt Eng'),
        ('03', 'Cloud AI &amp; MLOps', 'Azure AI · AWS Bedrock · SageMaker · GCP · Docker · K8s'),
        ('04', 'AI Infrastructure', 'Python · FastAPI · FAISS · Pinecone · Kafka · Redis'),
    ]
    save('expertise', 250, ''.join(
        card(x, y, 425, 110)
        + t(x + 20, y + 26, n, 13, accent, 700)
        + t(x + 20, y + 58, a, 24, fg, 700)
        + t(x + 20, y + 85, b, 15, muted)
        for i, (n, a, b) in enumerate(skills)
        for x, y in [(15 + i % 2 * 445, 10 + i // 2 * 120)]
    ))

    # ── Professional experience timeline ──
    exp_body = t(25, 34, 'PROFESSIONAL EXPERIENCE / TATA CONSULTANCY SERVICES', 16, accent, 700)
    for i, (org, role, period, tag) in enumerate(EXPERIENCE):
        y = 60 + i * 68
        exp_body += (
            card(15, y, 870, 58)
            + t(30, y + 24, org, 20, fg, 700)
            + t(30, y + 46, role, 15, muted)
            + t(680, y + 24, period, 14, muted)
            + t(830, y + 24, tag, 14, accent, 700)
        )
    save('experience', 345, exp_body)

    # ── Domain cards ──
    domain_body = t(25, 34, 'DOMAIN EXPERIENCE', 16, accent, 700)
    for i, (domain, desc) in enumerate(DOMAINS):
        y = 55 + i * 78
        domain_body += (
            card(15, y, 870, 68)
            + t(30, y + 28, domain, 22, fg, 700)
            + t(30, y + 52, desc, 15, muted)
        )
    save('domains', 300, domain_body)

    # ── Projects ──
    for i, (a, b, c) in enumerate(PROJECTS):
        save(
            f'project-{i}', 125,
            card(10, 8, 880, 109)
            + t(30, 34, f'PROJECT / 0{i + 1}', 14, accent, 700)
            + t(30, 68, a, 28, fg, 700)
            + t(30, 96, b + '  ·  ' + c, 17, muted)
            + t(835, 66, '↗', 30, accent)
        )

    # ── Architecture diagram ──
    arch_agents = [
        (25, 50, 'Orchestrator', 'State · planning · routing'),
        (320, 50, 'LLM Judge', 'Scoring · filtering · quality'),
        (615, 50, 'Retrieval agent', 'RAG · FAISS · embeddings'),
        (25, 145, 'Code Reviewer', 'Diff analysis · risk routing'),
        (320, 145, 'Tool agent', 'MCP · execution · validation'),
        (615, 145, 'Policy gate', 'Human approval · audit trail'),
    ]
    arch_body = t(25, 34, 'REFERENCE ARCHITECTURE / PRODUCTION MULTI-AGENT SYSTEM', 16, accent, 700)
    arch_body += ''.join(
        card(x, y, 260, 76) + t(x + 15, y + 30, a, 19, fg, 700) + t(x + 15, y + 54, b, 15, muted)
        for x, y, a, b in arch_agents
    )
    # connector lines from top row to bottom row
    arch_body += ''.join(
        f'<path d="M{sx} 126 V140 L{dx} 145" fill="none" stroke="{accent}" stroke-width="2"/>'
        for sx, dx in [(155, 155), (450, 450), (745, 745)]
    )
    arch_body += (
        t(25, 260, 'Deterministic policy gates  ·  LLM judge scoring  ·  Human-in-the-loop', 20, fg, 600)
        + t(25, 282, 'Illustrative reference design from production Healthcare GenAI work at TCS.', 14, muted)
    )
    save('architecture', 300, arch_body)

    # ── Certifications ──
    certs = [
        'LangChain for LLM Application Development',
        'Building Systems with the ChatGPT API',
        'Generative AI with LLMs (AWS)',
        'Microsoft Certified: Azure AI Fundamentals',
        'KX Advanced Course, Levels 1–3',
    ]
    cert_body = t(25, 34, 'CERTIFICATIONS', 16, accent, 700)
    for i, c in enumerate(certs):
        y = 55 + i * 36
        cert_body += card(15, y, 870, 28) + t(30, y + 20, '✓  ' + c, 16, fg, 600)
    save('certifications', 245, cert_body)

    # ── Analytics (live from GitHub API) ──
    if DATA is None:
        if not (ROOT / f'analytics-{theme}.svg').exists():
            save('analytics', 90, t(25, 52, 'Analytics will appear after the first workflow run.', 23))
    else:
        repos = DATA
        langs = Counter(r['language'] for r in repos if r.get('language'))
        recent = sorted(repos, key=lambda r: r.get('pushed_at') or '', reverse=True)[:4]
        body = (
            t(25, 35, 'PUBLIC ENGINEERING ACTIVITY', 16, accent, 700)
            + card(15, 50, 425, 85)
            + card(460, 50, 425, 85)
            + t(35, 90, len(repos), 32, accent, 700)
            + t(35, 117, 'Original public repositories', 16, muted)
            + t(480, 90, len(langs), 32, accent, 700)
            + t(480, 117, 'Primary languages represented', 16, muted)
            + t(25, 165, 'Primary language by repository count', 20, fg, 700)
        )
        for i, (lang, n) in enumerate(langs.most_common(5)):
            y = 190 + i * 32
            body += (
                t(25, y + 15, lang, 15)
                + f'<rect x="190" y="{y}" width="{max(2, 250 * n / max(langs.values()))}" '
                f'height="17" rx="5" fill="{accent}"/>'
                + t(450, y + 15, n, 15, muted)
            )
        body += t(510, 165, 'Recently pushed repositories', 20, fg, 700)
        for i, r in enumerate(recent):
            body += t(510, 195 + i * 32, r['name'][:31], 16, muted)
        body += t(25, 375, 'Updated ' + datetime.now(timezone.utc).strftime('%Y-%m-%d UTC'), 13, muted)
        save('analytics', 395, body)


def fetch():
    out = []
    page = 1
    while True:
        headers = {
            'Accept': 'application/vnd.github+json',
            'User-Agent': 'AI-Engineer-OS',
        }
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
