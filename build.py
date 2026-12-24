from layouts import read, data, sheet
from bulletin import weekly, agenda
from sister import outside
import argparse, json, shutil, tempfile
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from playwright.sync_api import sync_playwright
import pymupdf

def render(browser, folder, name, pages, mobile=False):
    css=read("press.css").replace("HEADING",data("heading.ttf","font/ttf")).replace("BODYFONT",data("brawler-Brawler-Regular.ttf","font/ttf"))
    nav='<nav>'+''.join(f'<a href="#p{i}">{s}</a>' for i,s in enumerate(['Front','Diary','Features','Fun'],1))+'</nav>' if mobile and len(pages)==4 else ''
    doc=f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{name} | The Family Press</title><style>{css}</style><body>'+nav+''.join(pages)+'</body></html>'
    tab=browser.new_page()
    tab.context.set_offline(True)
    tab.set_content(doc)
    tab.evaluate('document.fonts.ready')
    if mobile:
        for w in [320,390,760,1024]:
            tab.set_viewport_size(dict(width=w,height=844))
            tab.evaluate("document.fonts.ready")
            assert tab.evaluate("document.documentElement.scrollWidth")<=w,(name,w)
        (folder/(name+'.html')).write_text(doc,encoding='utf8')
    tab.emulate_media(media='print')
    sizes=tab.evaluate('Array.from(document.querySelectorAll("section"),s=>[s.scrollWidth,s.scrollHeight,s.querySelector("footer").getBoundingClientRect().bottom-s.getBoundingClientRect().top])')
    assert all(w<=816 and h<=1056 and bottom<=1017 for w,h,bottom in sizes),(name,sizes)
    print(name,sizes)
    pdf=tab.pdf(prefer_css_page_size=True,print_background=True)
    tab.close()
    with pymupdf.open(stream=pdf,filetype='pdf') as check:
        assert len(check)==len(pages)
        assert all(p.rect.width==612 and p.rect.height==792 for p in check)
    (folder/(name+'.pdf')).write_bytes(pdf)

def build():
    parser=argparse.ArgumentParser()
    parser.add_argument('--sister-cities',action='store_true')
    parser.add_argument('--channel',default='chrome')
    args=parser.parse_args()
    # A shareable letter is built on its own, without loading any household file.
    d=None if args.sister_cities else json.loads(read('issue.json'))
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        folder=Path(tmp)
        browser=pw.chromium.launch(channel=args.channel)
        if args.sister_cities:
            render(browser,folder,'Christmas',[outside(json.loads(read('sister.json')))],True)
        else:
            pages=weekly(d)
            render(browser,folder,'Bennett-Bulletin',pages,True)
            render(browser,folder,'Refrigerator',pages[1:2])
            render(browser,folder,'Council-Proof',weekly(d,True))
            render(browser,folder,'Agenda',[agenda()])
        browser.close()
        for license in Path('assets').glob('*OFL.txt'):
            shutil.copy(license,folder)
        out=Path('sister-cities' if args.sister_cities else 'demo')
        out.mkdir(exist_ok=True)
        with ZipFile('Sister-Cities.zip' if args.sister_cities else 'Family-Press.zip','w',ZIP_DEFLATED) as z:
            for f in folder.iterdir():
                z.write(f,f.name)
                shutil.copy(f,out)

if __name__=='__main__':
    build()
