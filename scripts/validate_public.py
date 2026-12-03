from pathlib import Path
from hashlib import sha256
from urllib.parse import urlparse, unquote
import json, re, sys
from bs4 import BeautifulSoup

sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
errors=[]
def check(ok, message):
    if not ok:
        errors.append(message)
def hash_bytes(data):
    return sha256(data).hexdigest()
source=json.loads((ROOT/'template/source.json').read_text(encoding='utf-8'))
shell=(ROOT/'template/editorial.html').read_bytes().decode('utf-8')
css=(ROOT/'template/editorial.css').read_bytes().decode('utf-8')
check(hash_bytes(css.encode('utf-8'))==source['style_sha256'],'CSS source mismatch')
check(hash_bytes(shell.encode('utf-8'))==source['template_sha256'],'Shell source mismatch')
library=json.loads((DOCS/'library.json').read_text(encoding='utf-8'))
check(len(library)==50 and len({p['id'] for p in library})==50,'50 unique paper records required')
files=list(DOCS.rglob('*.html'))
check(len(files)==53,'53 HTML pages required')
local_count=0
pdf_ids=set()
external=set()
for path in files:
    raw=path.read_bytes().decode('utf-8')
    soup=BeautifulSoup(raw,'html.parser')
    style=re.search(r'<style>(.*?)</style>',raw,re.S).group(1)
    title=re.search(r'<title>(.*?)</title>',raw,re.S).group(1)
    pre,post=shell.replace('$title',title).replace('$styles',css).split('$article')
    check(raw.startswith(pre) and raw.endswith(post),'Shell changed '+path.name)
    check(hash_bytes(style.encode('utf-8'))==source['style_sha256'],'CSS changed '+path.name)
    check(len(soup.select('body > article'))==1,'Article structure '+path.name)
    check(not soup.find_all(['script','aside','nav','button','iframe']),'Unrequested UI '+path.name)
    for a in soup.find_all('a',href=True):
        u=urlparse(a['href'])
        if u.scheme in ('https','http'):
            external.add(a['href'])
            for p in library:
                if a['href'].split('#')[0]==p['pdf_url']:
                    pdf_ids.add(p['id'])
            continue
        check(not u.scheme,'Unsupported scheme '+path.name)
        target=(path.parent/unquote(u.path)).resolve()
        check(target.is_relative_to(DOCS.resolve()),'Link leaves document root '+a['href'])
        check(target.exists(),'Missing target '+str(path.relative_to(ROOT))+': '+a['href'])
        local_count+=1
check(len(pdf_ids)==50,'All 50 papers need official PDF links')
allowed_dirs={'docs','template','scripts','checks'}
for path in ROOT.rglob('*'):
    if not path.is_file() or '.git' in path.relative_to(ROOT).parts:
        continue
    rel=path.relative_to(ROOT)
    check(rel.parts[0] in allowed_dirs or len(rel.parts)==1,'Unexpected file area '+str(rel))
    check(path.suffix.lower() not in ('.pdf','.zip','.png','.log'),'Private/raw artifact '+str(rel))
    if path.suffix.lower() in ('.html','.json','.md','.py','.bib','.css'):
        raw=path.read_text(encoding='utf-8')
        check(not re.search(r'[A-Za-z]:[/\\]Users[/\\]|file:///[A-Za-z]|github_pat_[A-Za-z0-9_]{12,}|gh[opusr]_[A-Za-z0-9]{20,}',raw),'Local path or secret-shaped content '+str(rel))
check(not (ROOT/'qa_archive').exists(),'Private Q&A must not be published')
check(not list(ROOT.rglob('*.pdf')),'PDF copies must remain local')
check(len(list((DOCS/'readings').glob('P*.md')))==50,'50 Markdown records required')
report={'ok':not errors,'errors':errors,'paper_count':len(library),'html_count':len(files),'local_links_checked':local_count,'official_pdf_linked_papers':len(pdf_ids),'external_links':len(external),'css_sha256':source['style_sha256'],'template_sha256':source['template_sha256'],'raw_pdf_files':0,'private_qa_files':0}
(ROOT/'checks').mkdir(exist_ok=True)
(ROOT/'checks/public_validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
raise SystemExit(0 if report['ok'] else 1)
