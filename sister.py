from html import escape
from layouts import sheet

def outside(record):
    # Only this separately reviewed text can reach the outside template.
    keys={'audience','approved','title','greeting','paragraphs','signature'}
    if set(record)!=keys or record['approved'] is not True or record['audience']!='outside':
        raise ValueError("Outside approval or exact fields missing")
    paras=''.join('<p>'+escape(s)+'</p>' for s in record['paragraphs'])
    return sheet(1,"The Bennett family Christmas letter","Winter 2027",f"""
    <h1>{escape(record['title'])}</h1><small>✦ &nbsp; The Bennett Bulletin • Sister Cities edition &nbsp; ✦</small>
    <div class="letter"><i>{escape(record['greeting'])}</i><br><br>{paras}<br>
    <h3>{escape(record['signature'])}</h3></div><aside>With love from the Bennetts and Biscuit, our dog</aside>
    <div style="text-align:center;font:13px/1.45 Arial,sans-serif">
      Build your own family newspaper at
      <a style="color:inherit" href="https://github.com/Candlemere/family-press">github.com/Candlemere/family-press</a>
      (access by invitation)
    </div>""")
