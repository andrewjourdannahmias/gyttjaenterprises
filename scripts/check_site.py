from html.parser import HTMLParser
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.fragments = []
        self.csp = None
        self.canonical = None
    def handle_starttag(self, tag, attributes):
        a = dict(attributes)
        assert 'style' not in a, 'Inline style bypasses external stylesheet policy'
        assert not any(k.startswith('on') for k in a), 'Inline event handler'
        if 'id' in a:
            assert a['id'] not in self.ids, 'Duplicate ID'
            self.ids.add(a['id'])
        if tag == 'script':
            assert a.get('src') == '/site.js' and 'defer' in a
        if tag == 'meta' and a.get('http-equiv', '').lower() == 'content-security-policy':
            self.csp = a['content']
        if tag == 'link' and a.get('rel') == 'canonical':
            self.canonical = a['href']
        if a.get('href', '').startswith('#'):
            self.fragments.append(a['href'][1:])

for name in ['index.html', '404.html']:
    text = (ROOT / name).read_text()
    page = Page()
    page.feed(text)
    assert page.csp
    directives = {d.split()[0]: d.split()[1:] for d in page.csp.split(';') if d.strip()}
    # Own scripts plus the Cloudflare Web Analytics beacon only; no inline or eval.
    assert directives.get('script-src') == ["'self'", 'https://static.cloudflareinsights.com']
    assert "'unsafe-inline'" not in page.csp and "'unsafe-eval'" not in page.csp
    # Same-origin only: the beacon reports to this site's /cdn-cgi/rum.
    assert directives.get('connect-src') == ["'self'"]
    assert directives.get('form-action') == ["'none'"]
    # Fonts are self-hosted: no visitor IP addresses go to Google Fonts.
    assert directives.get('style-src') == ["'self'"] and directives.get('font-src') == ["'self'"]
    assert 'fonts.googleapis.com' not in text and 'fonts.gstatic.com' not in text
    assert '<style' not in text and '<script>' not in text
    assert set(page.fragments) <= page.ids, 'Broken page anchor'
    if name == 'index.html':
        assert page.canonical == 'https://gyttjaenterprises.com/'
assert (ROOT/'CNAME').read_text().strip() == 'gyttjaenterprises.com'
sitemap = ET.parse(ROOT/'sitemap.xml')
assert [e.text for e in sitemap.findall('.//{*}loc')] == ['https://gyttjaenterprises.com/']
assert 'Sitemap: https://gyttjaenterprises.com/sitemap.xml' in (ROOT/'robots.txt').read_text()
for name in ['styles.css', 'site.js', 'SECURITY.md']:
    assert (ROOT/name).read_text().strip()
assert '<link rel="stylesheet" href="/fonts/fonts.css">' in (ROOT/'index.html').read_text()
font_css = ROOT/'fonts'/'fonts.css'
font_files = re.findall(r"url\('([^']+)'\)", font_css.read_text())
assert font_files and all((font_css.parent/f).is_file() for f in font_files), 'fonts/fonts.css points to a missing font file'
assert re.search(r'^\s*cp -r --parents fonts _site/$', (ROOT/'.github/workflows/publish-pages.yml').read_text(), re.M), 'publish-pages.yml must publish the fonts folder'
print('HTML, asset, self-hosted font, security-policy, anchor and sitemap checks passed.')
