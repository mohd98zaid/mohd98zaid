from pathlib import Path
from html import escape
from collections import Counter
from datetime import datetime, timezone
import json, os, sys, urllib.request
ROOT=Path(__file__).resolve().parents[1]/'assets'
ROOT.mkdir(exist_ok=True)
PROJECTS=[('HEDGE-OS','Trading intelligence','Risk-aware decision workflows'),('DataHunt Agent','Agentic research','Discovery and research orchestration'),('CardWise AI','Financial optimization','Credit card decision support'),('AI Autofill','Browser automation','AI-assisted form completion')]
THEMES={'dark':('#0b1220','#142034','#e8f1ff','#a8b8cf','#56e1e9','#293d55'),'light':('#f1f5fa','#ffffff','#17283e','#465a73','#007c89','#cbd8e6')}
def render(theme):
 bg,surface,fg,muted,accent,border=THEMES[theme]
 def t(x,y,s,size=20,color=fg,weight=400):
  return f'<text x="{x}" y="{y}" font-family="system-ui,Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(str(s))}</text>'
 def card(x,y,w,h):
  return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{surface}" stroke="{border}"/>'
 def save(name,h,body):
  (ROOT/f'{name}-{theme}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{h}" viewBox="0 0 900 {h}"><title>{name}</title><rect width="900" height="{h}" rx="20" fill="{bg}"/>{body}</svg>',encoding='utf-8')
 nodes=[(710,55),(810,90),(690,155),(835,190),(760,120),(850,35)]
 network=''.join(f'<path d="M760 120 L{x} {y}" stroke="{accent}" opacity=".35"/>' for x,y in nodes)+''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{accent}"><animate attributeName="opacity" values=".4;1;.4" dur="4s" repeatCount="indefinite"/></circle>' for x,y in nodes)
 save('hero',240,network+t(32,40,'AI ENGINEER OS  /  02',15,accent,700)+t(32,105,'Mohammad Zaid',48,fg,700)+t(32,148,'GenAI Architect & AI Engineer',26,accent,600)+t(32,188,'Reliable agents. Scalable systems.',23)+t(32,216,'ENGINEERING INTELLIGENCE  /  DELIVERING IMPACT',13,muted))
 save('impact',135,''.join(card(x,12,280,111)+t(x+18,65,v,38,accent,700)+t(x+18,94,l,15,muted) for x,v,l in [(15,'5.7+','Years of experience'),(310,'60%','Documentation overhead reduction'),(605,'80%+','Design system compliance')]))
 skills=[('01','Generative AI','LLMs · RAG · Fine-tuning'),('02','Agentic systems','LangGraph · CrewAI · MCP'),('03','Cloud & LLMOps','Azure · AWS · GCP'),('04','AI infrastructure','Python · FastAPI · Docker')]
 save('expertise',250,''.join(card(x,y,425,110)+t(x+20,y+26,n,13,accent,700)+t(x+20,y+58,a,24,fg,700)+t(x+20,y+85,b,17,muted) for i,(n,a,b) in enumerate(skills) for x,y in [(15+i%2*445,10+i//2*120)]))
 for i,(a,b,c) in enumerate(PROJECTS):
  save(f'project-{i}',125,card(10,8,880,109)+t(30,34,f'PROJECT / 0{i+1}',14,accent,700)+t(30,68,a,28,fg,700)+t(30,96,b+'  ·  '+c,19,muted)+t(835,66,'↗',30,accent))
 save('architecture',300,t(25,34,'REFERENCE ARCHITECTURE / CONTROLLED AGENTIC AI',16,accent,700)+''.join(card(x,y,260,76)+t(x+15,y+30,a,19,fg,700)+t(x+15,y+54,b,15,muted) for x,y,a,b in [(320,50,'Orchestrator','State · planning · routing'),(25,145,'Retrieval agent','Grounded context'),(320,145,'Tool agent','Authorized execution'),(615,145,'Review agent','Policy · evaluation')])+''.join(f'<path d="M450 126 V135 H{x} V145" fill="none" stroke="{accent}" stroke-width="2"/>' for x in [155,450,745])+t(25,260,'Deterministic policy gates  ·  Human approval  ·  Audit trail',20,fg,600)+t(25,282,'Illustrative reference design, not a deployed system diagram.',14,muted))
 if DATA is None:
  if not (ROOT/f'analytics-{theme}.svg').exists(): save('analytics',90,t(25,52,'Analytics will appear after the first workflow run.',23))
 else:
  repos=DATA; langs=Counter(r['language'] for r in repos if r.get('language')); recent=sorted(repos,key=lambda r:r.get('pushed_at') or '',reverse=True)[:4]
  body=t(25,35,'PUBLIC ENGINEERING ACTIVITY',16,accent,700)+card(15,50,425,85)+card(460,50,425,85)+t(35,90,len(repos),32,accent,700)+t(35,117,'Original public repositories',16,muted)+t(480,90,len(langs),32,accent,700)+t(480,117,'Primary languages represented',16,muted)+t(25,165,'Primary language by repository count',20,fg,700)
  for i,(lang,n) in enumerate(langs.most_common(5)):
   y=190+i*32; body+=t(25,y+15,lang,15)+f'<rect x="190" y="{y}" width="{max(2,250*n/max(langs.values()))}" height="17" rx="5" fill="{accent}"/>'+t(450,y+15,n,15,muted)
  body+=t(510,165,'Recently pushed repositories',20,fg,700)
  for i,r in enumerate(recent): body+=t(510,195+i*32,r['name'][:31],16,muted)
  body+=t(25,375,'Updated '+datetime.now(timezone.utc).strftime('%Y-%m-%d UTC'),13,muted)
  save('analytics',395,body)
def fetch():
 out=[]; page=1
 while True:
  headers={'Accept':'application/vnd.github+json','User-Agent':'AI-Engineer-OS'}
  if os.getenv('GITHUB_TOKEN'): headers['Authorization']='Bearer '+os.environ['GITHUB_TOKEN']
  req=urllib.request.Request(f'https://api.github.com/users/mohd98zaid/repos?per_page=100&page={page}',headers=headers)
  with urllib.request.urlopen(req,timeout=30) as res: batch=json.load(res)
  out.extend(r for r in batch if not r['private'] and not r['fork'])
  if len(batch)<100:return out
  page+=1
DATA=None if '--static' in sys.argv else fetch()
for theme in THEMES: render(theme)
