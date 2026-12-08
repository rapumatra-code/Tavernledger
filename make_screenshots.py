"""Render TavernLedger screenshots (PNG) from live Onyx testnet data via PIL.
Used because no headless browser is available; data verified live on gnoweb
2026-12-08 (3 contributors, 5 endorsements, 0.4 GNOT tipped, 0.1 claimed).
"""
from PIL import Image, ImageDraw, ImageFont

BG, CARD, FG, MUT, AMB, GRN = (24,16,12),(38,26,18),(245,230,211),(190,165,140),(245,176,65),(120,200,120)
def font(sz, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    try: return ImageFont.truetype(p, sz)
    except OSError: return ImageFont.load_default()
def canvas(title, sub, W=1280, H=800):
    img = Image.new("RGB",(W,H),BG); d = ImageDraw.Draw(img)
    d.text((48,36), title, font=font(38,True), fill=AMB)
    d.text((48,90), sub, font=font(19), fill=MUT)
    return img,d
def card(d,x,y,w,h): d.rounded_rectangle([x,y,x+w,y+h],16,fill=CARD,outline=(80,58,36))
def wrap(d, text, x, y, maxw, f, fill, lh=30):
    words, line = text.split(), ""
    for w in words:
        if d.textlength(line+" "+w, font=f) > maxw:
            d.text((x,y), line, font=f, fill=fill); y+=lh; line=w
        else: line = (line+" "+w).strip()
    if line: d.text((x,y), line, font=f, fill=fill); y+=lh
    return y

SUB = "Live on Gno.land Onyx testnet (onyx-1) · gno.land/r/g166s6xn...dv9a/tavernledger"

# 1 home
img,d = canvas("TavernLedger — the ledger so far", SUB)
stats = [("Contributors","3"),("Endorsements","5"),("Total tipped","0.4 GNOT"),
         ("Claimed","0.1 GNOT"),("Waiting to be claimed","0.3 GNOT")]
x=48
for label,val in stats:
    card(d,x,150,228,130)
    d.text((x+20,175), val, font=font(34,True), fill=GRN)
    wrap(d,label,x+20,225,190,font(17),MUT,22); x+=244
card(d,48,320,1184,245)
d.text((80,345),"Recent endorsements",font=font(26,True),fill=FG)
lines = [
 'Docs Druid endorsed for community by Mira the Reviewer — "Answered newcomer questions patiently all week"',
 'Docs Druid endorsed for docs by Raknight — "Turned our rough notes into a guide newcomers actually finish" (+0.1 GNOT tip)',
 'Raknight endorsed for docs by Docs Druid — "Wrote a clear deploy guide anyone can follow"',
 'Raknight endorsed for code by Mira the Reviewer — "Shipped the TavernLedger realm with full test coverage" (+0.2 GNOT tip)',
]
y=390
for L in lines: y=wrap(d,L,80,y,1120,font(18),FG,26)+4
card(d,48,590,1184,165)
d.text((80,612),"How it works",font=font(26,True),fill=FG)
wrap(d,"Register a profile, endorse a peer for concrete work in 8 categories with a note, "
       "attach a GNOT tip, claim accumulated tips in one call. No self-endorsement, one "
       "endorsement per peer per category, tipped = claimed + pending.",80,655,1120,font(19),MUT,28)
img.save("screenshots/1-home.png")

# 2 leaderboard
img,d = canvas("TavernLedger leaderboard", SUB)
wrap(d,"Score = 10 per endorsement + 5 per distinct endorsing peer + tip bonus "
       "(1 point per 0.1 GNOT, capped at 50). Breadth wins; money alone cannot buy rank.",
     48,140,1184,font(20),MUT,30)
rows = [("1","Raknight","First Round","32","2","2","0.2 GNOT"),
        ("2","Docs Druid","First Round","31","2","2","0.1 GNOT"),
        ("3","Mira the Reviewer","First Round","16","1","1","0.1 GNOT")]
y=230
card(d,48,y,1184,64)
for txt,xx in [("#",80),("Contributor",140),("Badge",520),("Score",760),("Endorsements",860),("Peers",1040),("Tips",1120)]:
    d.text((xx,y+18),txt,font=font(19,True),fill=AMB)
y+=84
for r in rows:
    card(d,48,y,1184,84)
    for txt,xx in zip(r,[80,140,520,760,900,1050,1100]):
        d.text((xx,y+26),txt,font=font(23, xx==760),fill=GRN if xx==760 else FG)
    y+=104
wrap(d,"Badges from Newcomer to Pillar of the Tavern are derived from the ledger, never stored.",
     48,y+20,1184,font(19),MUT,28)
img.save("screenshots/2-leaderboard.png")

# 3 profile
img,d = canvas("Raknight — First Round · score 32", SUB)
card(d,48,150,1184,220)
y=wrap(d,"Solo builder shipping open-source tools and helping newcomers in the tavern.",80,180,1120,font(22),FG,32)
for L in ["Address  g166s6xn3h8ztuqslx4l69ayt5eqn4vfeuk3dv9a","Skills  go, review, docs",
          "Endorsements  2 from 2 peers","Tips received 0.2 GNOT · claimed 0 · pending (claimable) 0.2 GNOT"]:
    d.text((80,y+8),L,font=font(19),fill=MUT); y+=38
card(d,48,410,1184,300)
d.text((80,435),"What peers said",font=font(26,True),fill=FG)
y=490
for L in ['docs — "Wrote a clear deploy guide anyone can follow" · Docs Druid',
          'code — "Shipped the TavernLedger realm with full test coverage" · Mira the Reviewer (+0.2 GNOT)',
          "Endorsements by category: code 1 · docs 1"]:
    y=wrap(d,L,80,y,1120,font(20),FG,30)+10
img.save("screenshots/3-profile.png")
print("screenshots done")
