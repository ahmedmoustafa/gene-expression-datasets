from playwright.sync_api import sync_playwright
import shutil,subprocess,json
from pathlib import Path
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('google-chrome'))
    page=b.new_page()
    for path in ['README.md','irf6_worked_example.md','downloads-v1.1.0.md','notebooks/README.md','datasets/irf6/README.md']:
        html=subprocess.check_output(['gh','api','markdown','--input','-'],input=json.dumps({'text':Path(path).read_text(),'mode':'gfm','context':'ahmedmoustafa/gene-expression-datasets'}),text=True)
        page.set_content('<style>body{margin:16px;font:16px/1.5 Arial;overflow-wrap:break-word}table,pre{display:block;max-width:100%;overflow:auto}td{padding:4px}</style><article>'+html+'</article>')
        for width in [390,1366]:
            page.set_viewport_size(dict(width=width,height=840))
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),path
            assert not page.evaluate('''[...document.querySelectorAll('a[href]')].filter(a=>!a.textContent.trim()&&!a.getAttribute('aria-label')&&!a.querySelector('img[alt]')&&!a.classList.contains('anchor')).length'''),path
            assert page.locator('img:not([alt])').count()==0
            assert page.locator('table:not(:has(th))').count()==0
            for item in page.locator('details').all():
                summary=item.locator('summary').first
                summary.focus()
                summary.press('Enter')
                assert item.evaluate('e=>e.open')
                summary.press('Enter')
        print('RESULT rendered',path,page.locator('details').count())
