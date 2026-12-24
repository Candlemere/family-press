import datetime as dt
from layouts import picture, story, sheet

def schedule(d, start, proof):
    headings=["Date","High °F","Town diary","Reads first","Supper"]
    rows=[]
    for i,(day,weather,event,meal) in enumerate(d["days"]):
        date=start+dt.timedelta(days=i)
        assert date.strftime("%a")==day
        if proof and i==6: event="Vote on garden"
        if proof and i==5: meal="Vote on pancakes"
        reader=d["readers"][(date-dt.date.fromisoformat(d["anchor"])).days%len(d["readers"])]
        cells=[f"{day} {date.day}",weather,event,reader,meal]
        rows.append('<tr>'+''.join(f'<td data-label="{h}">{v}</td>' for h,v in zip(headings,cells))+'</tr>')
    return '<table><thead><tr>'+''.join(f'<th>{h}</th>' for h in headings)+'</tr></thead><tbody>'+''.join(rows)+'</tbody></table>'

def weekly(d, proof=False):
    start=dt.date.fromisoformat(d['start'])
    date=start.strftime('%A, %B %d, %Y').replace(' 0',' ')
    title=d['title']
    flag='COUNCIL PROOF • SUBJECT TO VOTE' if proof else d['town']+' • '+date
    def page(n,body):
        return sheet(n,title,flag,body)
    headline="Council to Vote on Backyard Wildlife Sanctuary" if proof else d['headline']
    deck="Shall we plant along the fence and build a nest box?" if proof else d['deck']
    lead=d['lead'].copy()
    if proof: lead[1]="Lucy proposes flowers along the sunny fence. Henry has offered three toy dump trucks. Council must choose a work day and approve a budget."
    front=sheet(1,d['volume'],d['price'],f"""
    <h1>{title}</h1><div class="bar"><span>Four pages</span><span>{flag}</span><span>Weekly</span></div>
    <h2>{headline}</h2><div class="deck">{deck}</div>
    <div class="wide"><div>{picture('front','Three children and Biscuit inspect a model nest box with its first visitor.')}
    <figcaption>One interested party declined to leave a forwarding address.</figcaption>
    <hr><p class="drop">{'</p><p>'.join(lead)}</p></div>
    <div>{''.join(story(*s) for s in d['briefs'])}</div></div>
    <div class="box"><small>The newsroom</small>Arthur & Margaret • Publishers &nbsp; / &nbsp; Theodore • Works &nbsp; / &nbsp; Lucy • Wildlife<br>Henry • Transport &nbsp; / &nbsp; Percival P. Quill • Staff cartoonist</div>""")
    vote="Pending · Should Friday supper be pancakes?" if proof else "Carried · Pancakes for supper on Friday. Jam supplied by Willow Bend."
    following=d["readers"][((start-dt.date.fromisoformat(d["anchor"])).days+7)%len(d["readers"])].split()[-1]
    duties=story("Civic duties","After supper","▲ Theodore wipes the table until it’s crumb-free. ● Lucy puts napkins in the hamper. ■ Henry pushes in every chair with Dad.",f"<b>Reading desk.</b> Skipped nights stay skipped. Trades need two willing readers and a parent. {following} leads next Sunday.")
    jobs=story("Classifieds • proposed" if proof else "Classifieds","Garden help wanted","<b>Paid • $2.</b> One sorter for ten plant markers. Claim with Arthur. Sort by name and read back each stack for payment.","<b>Volunteer.</b> Margaret seeks a photographer for the first bloom. Applicants must be willing to wait.")
    town=page(2,f"""<h2>Municipal Affairs</h2><div class="deck">The refrigerator edition • {start.strftime('%B')} {start.day}–{(start+dt.timedelta(days=6)).strftime('%b %d, %Y').replace(' 0',' ')}</div>
    {schedule(d,start,proof)}<small>Illustrative forecast issued Sunday • Pack boots Monday & Thursday</small>
    <aside><small>Petition 17 • Culinary affairs</small>{vote}</aside>
    <div class="row"><div>{duties}</div><div>{jobs}</div></div>
    <div class="box"><small>Public notice • If Saturday turns wet</small>
    {('Proposed plan' if proof else 'Garden crew')}: meet at the kitchen table to draw planting maps. Keep seedlings indoors.</div>""")
    feature=page(3,f"""<h2>The Curious Correspondent</h2>
    <div class="deck">A field journal for the residents of {d['town']}</div><hr>
    <div class="three">{''.join(story(*s) for s in d['features'])}</div>
    <aside><small>Word of the week</small><b>Sanctuary</b> &nbsp; / &nbsp; A place of safety. Which corner of the garden would you choose if you were the size of a sparrow?</aside>
    <div class="wide"><div>{story("A serial in six parts • III","The letter that tapped",*d['serial'])}
    <figcaption>Next week • The smallest postman in the woods</figcaption></div>
    <div class="box">{story("Sister city post","Willow Bend","Dear Henry,","Your request for a tractor has reached us. Our largest available vehicle is a wheelbarrow with one squeaky wheel. Does your garage have room?","Love, Grandpa")}</div></div>
    <hr><figcaption>Builder’s reference • Cornell Lab of Ornithology, NestWatch<br>nestwatch.org/learn/all-about-birdhouses/features-of-a-good-birdhouse/</figcaption>""")
    grid=d['grid']
    assert all(any(word in line for line in grid) for word in d['words'])
    fun=page(4,f"""<h2>The Funny Pages</h2><small>Percival P. Quill & Biscuit &nbsp; • &nbsp; “Just a little hole”</small>
    {picture('comic','Quill shows Biscuit a seed. Biscuit digs a crater and waits proudly at the bottom.')}
    <div class="wide"><div>{picture('color','Color the chickadee, flowers and butterfly. Find the hidden reporter.')}
    <figcaption>Color the new neighborhood. Where is Percival hiding?</figcaption></div>
    <div><div class="box"><small>Search the garden</small><pre>{chr(10).join(grid)}</pre>Find these words going from left to right.<p><b>{' · '.join(d['words'])}</b></p></div>
    {story("Joke desk","What does a bird use to fix a roof?","<center>Duck tape!</center>")}
    </div></div><hr><div class="row">{story("Weekly mission","Be a sound detective","Close your eyes outside. Count three sounds. Draw what made each one.")}
    {story("Clip & vote • Pick a story","Next week’s scoop","□ Dinosaur footprints<br>□ How cranes lift a truck")}</div>""")
    return [front,town,feature,fun]

def agenda():
    items=[
        ("02 min","Opening","Private weigh-ins first. Height check only in January, April, July and October. Start the editorial record afterward."),
        ("03 min","Old business","Celebrate Lucy’s news. Are the plant labels ready? Who can return the library books?"),
        ("04 min","Diary","Check the visit from Willow Bend and each first reader. Confirm Friday supper by a show of hands on Petition 17."),
        ("03 min","Public works","Vote on the sanctuary. Confirm Saturday at ten, the rain plan and the $2 job. Who will check the work?"),
        ("03 min","Newsroom","Read Henry’s quote back to him. Keep or cut? Take a question from each resident and collect ballots."),
        ("02 min","Sign-off","Read back changes, owners and dates. Hold disputed items. One publisher reviews the revised proof before printing.")]
    blocks=''.join(f'<div><b>{time} &nbsp; / &nbsp; {title}</b><p>{desc}</p><hr></div>' for time,title,desc in items)
    return sheet(1,"Maplewood town council","Sunday • Chair’s copy",f"""<h2>Before we go to press</h2>
    <div class="deck">17 minutes • Bring the proof and a pencil</div>{blocks}
    <div class="box">Changes __________________________________________<br><br>
    Approved by _________________________ &nbsp; □ Hold &nbsp; □ Print household copies</div>""")


