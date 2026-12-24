import base64
from pathlib import Path

def read(name):
    return Path(name).read_text(encoding="utf-8-sig")

def data(name, mime="image/png"):
    return "data:"+mime+";base64,"+base64.b64encode((Path("assets")/name).read_bytes()).decode()

def picture(name, alt):
    return f'<img src="{data(name+".png")}" alt="{alt}">'

def story(label, title, *paras):
    return f'<article><small>{label}</small><h3>{title}</h3>'+''.join(f'<p>{p}</p>' for p in paras)+'</article>'

def sheet(no, left, right, body, imprint="The Family Press"):
    return f"""<section id="p{no}"><header><span>{left}</span><span>✦</span><span>{right}</span></header>
    <main>{body}</main><footer><span>{imprint}</span><span>Fictional demonstration</span><span>{no}</span></footer></section>"""


