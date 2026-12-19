#!/usr/bin/env python3
"""Build a portable, crawlable portfolio with no runtime dependencies."""
import html, json, os, re, shutil
from pathlib import Path
ROOT=Path(__file__).parent
OUT=ROOT/'dist'
ORIGIN=os.environ.get('SITE_URL','https://alaudazzi.com').rstrip('/')
BASE_PATH=os.environ.get('SITE_BASE_PATH','').rstrip('/')
PREVIEW=os.environ.get('SITE_PREVIEW','').lower()=='true'
shutil.copytree(ROOT/'assets',OUT/'assets',dirs_exist_ok=True)
e=html.escape
LINKEDIN_URL='https://www.linkedin.com/in/alaudazzi/'
GITHUB_URL='https://github.com/alaudazzi'
ARROW='<svg aria-hidden="true" viewBox="0 0 24 24" fill="none"><path d="M5 12h14m-6-6 6 6-6 6" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
EXTERNAL='<svg aria-hidden="true" viewBox="0 0 24 24" fill="none"><path d="M6 18 18 6M6 6h12v12" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
projects = [{'slug': 'google-geoga',
  'company': 'Google',
  'category': 'Information architecture',
  'role': 'Information architecture, content migration, documentation maintenance',
  'audience': 'Engineers and analysts across Google Geo',
  'quote': 'The documentation on our GeoGA website is very good, much better than in previous years, '
           'detailed, clear, and organized in an easy-to-understand way.',
  'attribution': 'Product Manager, GeoGA',
  'links': [('Doc site overview · Google Drive',
             'https://drive.google.com/open?id=1DDkBNUB0pY7Jtjutlh6b1yg_3wkqM26H')],
  'kind': 'architecture'},
 {'slug': 'elastic-streams',
  'company': 'Elastic',
  'category': 'Technical documentation',
  'role': 'Documentation restructuring and conceptual content',
  'audience': 'Elastic Observability users',
  'links': [('Read the Streams documentation',
             'https://www.elastic.co/docs/solutions/observability/streams/streams')],
  'kind': 'streams'},
 {'slug': 'railway-content-strategy',
  'company': 'Independent strategy sample',
  'category': 'Content strategy and AI discovery',
  'role': 'Strategy design, measurement framework, technical audit planning',
  'audience': 'Content and growth teams at developer platforms',
  'links': [('Read the strategy · PDF', '/assets/railway-aeo-ai-visibility-strategy.pdf')],
  'kind': 'strategy'},
 {'slug': 'google-oolong',
  'company': 'Google',
  'category': 'Information architecture',
  'role': 'Site restructuring, content design, API decision support',
  'audience': 'New and experienced internal API users',
  'quote': 'With the new look and structure, the website is more user friendly and provides a better '
           'user experience for new clients who start using Oolong services for the first time.',
  'attribution': 'Software Engineer, User Location',
  'links': [('Before-and-after navigation (PDF)', '/assets/samples/oolong-before-after.pdf')],
  'kind': 'architecture'},
 {'slug': 'google-usability',
  'company': 'Google',
  'category': 'UX research',
  'role': 'Research planning, participant coordination, usability sessions, synthesis',
  'audience': 'Geo client teams',
  'links': [('Usability research plan (PDF)', '/assets/samples/geoga-research-plan.pdf'),
            ('Usability findings (PDF)', '/assets/samples/geoga-usability-report.pdf')],
  'kind': 'research'},
 {'slug': 'elastic-accessibility',
  'company': 'Elastic',
  'category': 'Accessibility and collaboration',
  'role': 'Scope definition, guidelines collaboration, cross-team coordination',
  'audience': 'Documentation teams and Cloud documentation readers',
  'kind': 'accessibility',
  'links': []},
 {'slug': 'google-experiment-codelab',
  'company': 'Google',
  'category': 'Developer education',
  'role': 'Tutorial development, subject-matter expert collaboration, sample integration, testing',
  'audience': 'GeoGA users learning to run experiments',
  'kind': 'education',
  'links': []}]

def read_copy(path):
 text=(ROOT/'content'/path).read_text().strip()
 headline,*parts=re.split(r'^## (.+)$',text,flags=re.M)
 return headline.removeprefix('# ').strip(),{
  section:body.strip() for section,body in zip(parts[::2],parts[1::2])
 }

def paragraphs(text):
 return ''.join(f'<p>{e(" ".join(block.splitlines()))}</p>' for block in re.split(r'\n\s*\n',text))

def route_links(document):
 if not BASE_PATH:
  return document
 # Project-site previews use a path prefix. Canonical URLs stay on the live domain.
 return re.sub(r'((?:href|src)="|url=)/(?!/)',lambda match:match[1]+BASE_PATH+'/',document)

CASE_SECTIONS={
 'Card summary':'short',
 'Overview':'summary',
 'Challenge':'context',
 'Outcome':'outcome',
 'Evidence note':'limit',
}
for project in projects:
 title,copy=read_copy(f"case-studies/{project['slug']}.md")
 project['title']=title
 project.update((key,copy[label]) for label,key in CASE_SECTIONS.items())
 steps=re.split(r'^### (.+)$',copy['What I did'],flags=re.M)[1:]
 project['actions']=[(heading,body.strip()) for heading,body in zip(steps[::2],steps[1::2])]

def a_link(label,url,cls='text-link'):
 ext=url.startswith('https://')
 return f'<a class="{cls}" href="{e(url,quote=True)}"'+(' target="_blank" rel="noopener noreferrer"' if ext else '')+f'>{e(label)}{EXTERNAL if ext else ARROW}</a>'

def masthead(active=''):
 links=''.join(
  f'<a href="{url}"'+(' aria-current="page"' if name==active else '')+f'>{name}</a>'
  for name,url in [('About','/'),('My work','/work/'),('Work timeline','/timeline/')]
 )
 return f'''<a class="skip-link" href="#main">Skip to content</a><header class="site-header wrap"><a class="brand" href="/">Arianna Laudazzi</a><nav aria-label="Main navigation">{links}</nav></header>'''

# Feather v4.29.2 icon paths. See dist/assets/FEATHER-LICENSE.txt.
CONTACT_ICONS={
 'map-pin': '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
 'mail': '<path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/>',
 'calendar': '<rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/>',
 'linkedin': '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/>',
 'github': '<path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"/>',
}

def contact_icon(name):
 return f'<svg aria-hidden="true" focusable="false" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{CONTACT_ICONS[name]}</svg>'

def footer():
 return f'''<section class="contact" id="contact" aria-label="Contact">
   <div class="wrap contact-links">
     <a class="contact-link" href="mailto:alaudazzi@gmail.com">{contact_icon('mail')}Email me</a>
     <a class="contact-link" href="https://calendly.com/alaudazzi/30min" target="_blank" rel="noopener noreferrer">{contact_icon('calendar')}Book a 30-minute call</a>
     <a class="contact-link" href="{LINKEDIN_URL}" target="_blank" rel="noopener noreferrer">{contact_icon('linkedin')}LinkedIn</a>
     <a class="contact-link" href="{GITHUB_URL}" target="_blank" rel="noopener noreferrer">{contact_icon('github')}GitHub</a>
   </div>
 </section>
 <footer class="wrap site-footer"><span>© 2026 Arianna Laudazzi</span><span>Technical writing · Content engineering</span></footer>'''

def page(path,title,desc,body,active='',schema=None):
 url=ORIGIN+path
 scripts='<script src="/assets/timeline.js" defer></script>' if path=='/timeline/' else ''
 robots_tag='<meta name="robots" content="noindex, follow">' if path=='/404/' or PREVIEW else ''
 person={
  '@type':'Person',
  '@id':ORIGIN+'/#arianna',
  'name':'Arianna Laudazzi',
  'url':ORIGIN+'/',
  'jobTitle':'Principal Technical Writer and Content Engineer',
  'description':'Principal technical writer and content engineer.',
  'image':ORIGIN+'/assets/arianna-portrait.png',
  'email':'mailto:alaudazzi@gmail.com',
  'knowsLanguage':['English','Italian','French','German'],
  'sameAs':[LINKEDIN_URL,GITHUB_URL],
  'knowsAbout':['Technical writing','Information architecture','Documentation engineering','Developer education','Content strategy'],
 }
 website={'@type':'WebSite','@id':ORIGIN+'/#website','url':ORIGIN+'/','name':'Arianna Laudazzi','publisher':{'@id':person['@id']}}
 webpage={
  '@type':'WebPage',
  '@id':url+'#webpage',
  'name':title,
  'description':desc,
  'url':url,
  'isPartOf':{'@id':website['@id']},
  **(schema or {}),
 }
 ld={'@context':'https://schema.org','@graph':[person,website,webpage]}
 text=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">{robots_tag}<title>{e(title)}</title><meta name="description" content="{e(desc,quote=True)}"><link rel="canonical" href="{url}"><meta name="theme-color" content="#f6f4ef"><meta property="og:type" content="website"><meta property="og:title" content="{e(title,quote=True)}"><meta property="og:description" content="{e(desc,quote=True)}"><meta property="og:url" content="{url}"><meta property="og:site_name" content="Arianna Laudazzi"><meta property="og:image" content="{ORIGIN}/assets/social-portrait.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Arianna Laudazzi — Principal Technical Writer and Content Engineer"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/assets/favicon-portrait.png" type="image/png"><link rel="preload" href="/assets/fonts/instrument-serif.ttf" as="font" type="font/ttf" crossorigin><link rel="preload" href="/assets/fonts/dm-sans.ttf" as="font" type="font/ttf" crossorigin><link rel="stylesheet" href="/assets/style.css">{scripts}<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script></head><body>{masthead(active)}<main id="main" tabindex="-1">{body}</main>{footer()}</body></html>'''
 target=OUT/path.strip('/')/'index.html' if path!='/' else OUT/'index.html'
 target.parent.mkdir(parents=True,exist_ok=True);target.write_text(route_links(text))

def case_card(project):
 slug=project['slug']
 return f'''<article class="case-card">
   <a href="/work/{slug}/" aria-labelledby="project-{slug}">
     <h3 id="project-{slug}">{e(project['title'])}</h3>
     <div class="case-card-details">
       <p>{e(project['short'])}</p>
       <p class="case-card-meta"><span>{e(project['company'])}</span><span>{e(project['category'])}</span></p>
     </div>
   </a>
 </article>'''

def writing_block(label, samples):
 links=[]
 for title,source,url in samples:
  link_title=f'{title} (PDF)' if url.endswith('.pdf') else title
  links.append(f'<li><a href="{e(url,quote=True)}"><span class="writing-link-title">{e(link_title)}</span> <span class="writing-source">{e(source)}</span></a></li>')
 return f'<div class="writing-block"><h3>{e(label)}</h3><ul>{"".join(links)}</ul></div>'

experience = [('Elastic',
  '2019–2026',
  'elastic.svg',
  ('Making Streams documentation task-focused', '/work/elastic-streams/')),
 ('Zürcher Kantonalbank', '2018–2019', 'zkb.svg', None),
 ('Google',
  '2016–2018',
  'google.svg',
  ('Testing GeoGA’s user journeys', '/work/google-usability/')),
 ('General Electric', '2015–2016', 'ge.png', None),
 ('Alstom Power',
  '2013–2015',
  'alstom.svg',
  ('GT13E2 product description (PDF)', '/assets/samples/gt13e2-product-description.pdf')),
 ('Sequans', '2011', 'sequans.svg', None),
 ('IBM', '2009–2012', 'ibm.svg', None),
 ('ILOG', '2000–2009', 'ilog.jpg', None)]

def timeline_entry(company, dates, logo, description, sample, expanded=False):
 open_attribute=' open' if expanded else ''
 return f'''<li class="timeline-entry">
   <details{open_attribute}>
     <summary class="timeline-summary">
       <span class="timeline-logo"><img src="/assets/logos/{logo}" alt="{e(company)}" width="112" height="36" decoding="async"></span>
       <span class="timeline-dates">{e(dates)}</span>
       <span class="timeline-toggle" aria-hidden="true"></span>
     </summary>
     <div class="timeline-detail"><p>{e(description)}</p></div>
   </details>
 </li>'''

_,timeline_copy=read_copy('timeline.md')
timeline_items=''.join(
 timeline_entry(company,dates,logo,timeline_copy[company],sample,expanded=index==0)
 for index,(company,dates,logo,sample) in enumerate(experience)
)
work_timeline=f'''<section class="wrap work-timeline timeline-page" id="work-timeline" aria-labelledby="timeline-heading">
  <div class="timeline-header">
    <h1 id="timeline-heading">Work timeline</h1>
    <button class="timeline-expand" type="button" aria-controls="timeline-roles" hidden>Expand all</button>
  </div>
  <ol class="timeline-list" id="timeline-roles">{timeline_items}</ol>
</section>'''

_,about_copy=read_copy('about.md')
about=f'''<h1 class="visually-hidden">About Arianna Laudazzi</h1>
<div class="wrap about-layout about-page">
  <div class="about-identity">
    <img class="about-portrait" src="/assets/arianna-portrait.png" alt="Illustrated portrait of Arianna Laudazzi" width="230" height="230" decoding="async">
    <ul class="about-contact">
      <li>{contact_icon('map-pin')}<span>Switzerland</span></li>
      <li>{contact_icon('mail')}<a href="mailto:alaudazzi@gmail.com">alaudazzi@gmail.com</a></li>
      <li>{contact_icon('github')}<a href="{GITHUB_URL}" target="_blank" rel="noopener noreferrer">github.com/alaudazzi</a></li>
      <li>{contact_icon('linkedin')}<a href="{LINKEDIN_URL}" target="_blank" rel="noopener noreferrer">linkedin.com/in/alaudazzi</a></li>
    </ul>
    <dl class="profile-facts"><dt>Languages</dt><dd>Italian, English, French, German</dd></dl>
  </div>
  <div class="about-body">
    {paragraphs(about_copy['Introduction'])}
    <h2 id="how-i-work">How I work</h2>
    {paragraphs(about_copy['How I work'])}
  </div>
</div>'''
page(
 '/',
 'Arianna Laudazzi | Principal Technical Writer & Content Engineer',
 'Arianna Laudazzi is a principal technical writer and content engineer focused on docs-as-code, AI-assisted documentation, and content discoverability.',
 about,
 'About',
 {'@type':'ProfilePage','mainEntity':{'@id':ORIGIN+'/#arianna'}},
)
page(
 '/timeline/',
 'Work Timeline | Arianna Laudazzi',
 'Arianna Laudazzi’s work history in technical writing and content engineering, from ILOG and IBM to Google and Elastic.',
 work_timeline,
 'Work timeline',
 {'@type':'ProfilePage','mainEntity':{'@id':ORIGIN+'/#arianna'}},
)

case_cards=''.join(case_card(project) for project in projects if project['slug']!='google-geoga')
_,writing_copy=read_copy('writing-samples.md')
writing_blocks=[]
for topic,copy in writing_copy.items():
 samples=[]
 for line in copy.splitlines():
  if not line.strip():
   continue
  match=re.fullmatch(r'- \[([^\]]+)\]\((https://[^)\s]+|/(?!/)[^)\s]+)\) — (.+)',line)
  if not match:
   raise ValueError(f'Invalid writing sample under {topic}: {line}')
  title,url,source=match.groups()
  samples.append((title,source,url))
 writing_blocks.append(writing_block(topic,samples))
work=f'''<section class="page-intro wrap work-intro">
  <div>
    <h1>My work</h1>
  </div>
  <nav class="work-nav" aria-label="On this page">
    <a class="text-link" href="#case-studies">Case studies</a>
    <a class="button" href="#writing">Writing samples</a>
  </nav>
</section>
<div class="wrap work-index" id="work-results">
  <section class="work-group" id="case-studies" aria-labelledby="case-studies-title" tabindex="-1">
    <h2 id="case-studies-title">Case studies</h2>
    <div class="case-grid">{case_cards}</div>
  </section>
  <section class="work-group" id="writing" aria-labelledby="writing-title" tabindex="-1">
    <h2 id="writing-title">Writing samples</h2>
    <div class="writing-grid">{"".join(writing_blocks)}</div>
    <p class="small-note writing-note">Published documentation is collaborative and can change over time. The historical Google samples include internal links.</p>
  </section>
</div>'''
page(
 '/work/',
 'My Work | Technical Writing Portfolio | Arianna Laudazzi',
 'Browse Arianna Laudazzi’s technical writing portfolio, including documentation case studies, tutorials, reference material, and UX research for Elastic and Google.',
 work,
 'My work',
 {'@type':'CollectionPage','about':{'@id':ORIGIN+'/#arianna'}},
)

for p in projects:
 result_heading='The proposal' if p['slug']=='railway-content-strategy' else 'The outcome'
 links=''.join(a_link(label,url,'button button-outline') for label,url in p['links'])
 note_block = f'<p class="evidence-note">{e(p["limit"])}</p>' if p.get('limit') else ''
 evidence_nav = '<a href="#evidence">View the work</a>' if p['links'] else ''
 evidence_block = ('<section id="evidence"><h2>View the work</h2><div class="evidence-links">'+links+'</div>'+('<p class="small-note">Google Drive links may require permission.</p>' if any('drive.google.com' in x[1] for x in p['links']) else '')+'</section>') if p['links'] else ''
 quote_block=f'<figure class="case-quote"><blockquote>“{e(p["quote"])}”</blockquote><figcaption>{e(p["attribution"])}</figcaption></figure>' if p.get('quote') else ''
 body=f'''<div class="wrap case-header"><a class="back-link" href="/work/#case-studies">All case studies</a><h1>{e(p['title'])}</h1><div class="project-meta"><span>{e(p['company'])}</span><span>{e(p['category'])}</span></div><p class="case-lede">{e(p['summary'])}</p></div><div class="wrap case-layout"><aside class="case-aside"><dl><dt>My contribution</dt><dd>{e(p['role'])}</dd><dt>Audience</dt><dd>{e(p['audience'])}</dd></dl><nav aria-label="On this page"><a href="#challenge">The challenge</a><a href="#contribution">What I did</a><a href="#outcome">{result_heading}</a>{evidence_nav}</nav></aside><article class="case-body"><section id="challenge"><h2>The challenge</h2><p>{e(p['context'])}</p></section><section id="contribution"><h2>What I did</h2>{''.join(f'<h3>{e(h)}</h3><p>{e(t)}</p>' for h,t in p['actions'])}</section><section id="outcome"><h2>{result_heading}</h2><p>{e(p['outcome'])}</p>{quote_block}{note_block}</section>{evidence_block}</article></div><section class="wrap next-project">{a_link('Explore more case studies','/work/#case-studies')}</section>'''
 schema={'@type':'CreativeWork','name':p['title'],'description':p['summary'],'url':ORIGIN+'/work/'+p['slug']+'/','author':{'@id':ORIGIN+'/#arianna'},'about':p['category']}
 page('/work/'+p['slug']+'/',p['title']+' — Arianna Laudazzi',p['summary'],body,'My work',schema)
page('/404/','Page not found — Arianna Laudazzi','Find Arianna Laudazzi’s portfolio and contact details.',f'<section class="page-intro wrap"><h1>Page not found</h1><p>Explore the portfolio or return to the About page.</p><div class="hero-actions">{a_link("Back to About","/","button")}{a_link("Explore work","/work/")}</div></section>')
shutil.copyfile(OUT/'404/index.html',OUT/'404.html')

# Keep old bookmarks working on hosts without static redirect support.
def redirect_page(path, destination, label):
 target=OUT/path.strip('/')/'index.html'
 target.parent.mkdir(parents=True,exist_ok=True)
 target.write_text(route_links(f'''<!doctype html>
<html lang="en"><meta charset="utf-8">
<title>{label} | Arianna Laudazzi</title>
<link rel="canonical" href="{ORIGIN}{destination.split('#',1)[0]}">
<meta http-equiv="refresh" content="0; url={destination}">
<p><a href="{destination}">{label}</a></p></html>'''))

redirect_page('/about/', '/', 'About Arianna Laudazzi')
redirect_page('/writing/', '/work/#writing', 'Browse writing samples')
(OUT/'_redirects').write_text('/about / 301\n/about/ / 301\n/about/index.html / 301\n/writing /work/#writing 301\n/writing/ /work/#writing 301\n/writing/index.html /work/#writing 301\n')
paths=['/','/work/','/timeline/']+['/work/'+p['slug']+'/' for p in projects]
last_modified={'/':'2026-12-13'}
sitemap_entries=[]
for path in paths:
 modified=f'<lastmod>{last_modified[path]}</lastmod>' if path in last_modified else ''
 sitemap_entries.append(f'<url><loc>{e(ORIGIN+path)}</loc>{modified}</url>')
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(sitemap_entries)+'</urlset>\n')
(OUT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+ORIGIN+'/sitemap.xml\n')
(OUT/'_headers').write_text('/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: DENY\n/assets/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n')
print(f'Built {len(paths)} pages for {ORIGIN}, plus two legacy redirects and a 404 page.')
