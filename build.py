"""Regenerate the static directory from companies.json. No third-party dependencies."""
from pathlib import Path
from html import escape
from datetime import date
from urllib.parse import urlsplit
import json, os
root=Path(__file__).resolve().parent
D=json.loads((root/'companies.json').read_text()); companies=D['companies']
def e(s): return escape(str(s),quote=True)
def a(url,label,cls,aria):
    if urlsplit(url).scheme!='https': raise ValueError('External links must use HTTPS')
    return f'<a class="{cls}" href="{e(url)}" target="_blank" rel="noopener noreferrer" aria-label="{e(aria)}">{e(label)}</a>'
cards=[]
for i,c in enumerate(companies,1):
    name=c['name']
    cards.append(f'''<article class="company" aria-labelledby="company-{i}"><div class="card-top"><span class="number" aria-hidden="true">{i:02d}</span><span class="location">{e(c['location'])}</span></div><div><h2 id="company-{i}">{a(c['website'],name,'company-name',name+' official website (opens in a new tab)')}</h2><span class="category">{e(c['industry'])}</span></div><p class="campus"><strong>Office:</strong> {e(c['campus'])}</p><p class="description">{e(c['description'])}</p><div class="actions">{a(c['careers'],'Explore Careers','apply','Explore careers at '+name+' (opens in a new tab)')}<p class="destination">{e(c['careerLabel'])}</p>{a(c['hrUrl'],'Find HR on LinkedIn','recruiter','Find HR and recruiters at '+name+' in Chennai on LinkedIn (opens in a new tab)')}</div></article>''')
dt=date.fromisoformat(D['verifiedAt']); html=(root/'template.html').read_text().replace('{{CARDS}}','\n'.join(cards)).replace('{{DATE_ISO}}',dt.isoformat()).replace('{{DATE_DISPLAY}}',f'{dt.day} {dt:%b %Y}')
base=os.environ.get('SITE_URL','').rstrip('/')
if base:
    if urlsplit(base).scheme!='https': raise ValueError('SITE_URL must use HTTPS')
    html=html.replace('content="cover.png"',f'content="{e(base)}/cover.png"').replace('<meta property="og:type"',f'<meta property="og:url" content="{e(base)}/"><meta property="og:type"',1)
(root/'index.html').write_text(html)
