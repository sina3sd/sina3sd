from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json
root = Path(__file__).resolve().parents[1]
assets=root/'assets'/'stack'
assets.mkdir(exist_ok=True)
font_path="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
mono_path="/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
# Each badge uses its own simple lettermark, not an external brand asset.
badges=[
 ('python','Python','PY','#66ccff'),
 ('typescript','TypeScript','TS','#80b6ff'),
 ('django','Django','DJ','#66f0bc'),
 ('django-rest','Django REST APIs','DR','#ffac9e'),
 ('fastapi','FastAPI','FA','#65f0c4'),
 ('postgresql','PostgreSQL','PG','#86baff'),
 ('sql','SQL / Relational','DB','#9eacff'),
 ('nosql','Non-relational DBs','NX','#b7a4ff'),
 ('docker','Docker','DK','#66ccff'),
 ('portainer','Portainer','PT','#a0e3ff'),
 ('traefik','Traefik','TR','#6de9e1'),
 ('harbor','Harbor','HB','#82d7ac'),
 ('linux','Linux','LX','#f2ca7b'),
 ('git','Git','GT','#ffa68e'),
 ('pytest','Pytest','PY','#b39aff'),
 ('selenium','Selenium','SE','#97e799'),
 ('playwright','Playwright','PW','#90e0b0'),
 ('postman','Postman','PM','#ffb18f'),
 ('api-testing','API Testing','AP','#b39aff'),
 ('e2e','E2E Automation','E2','#b39aff'),
]
scale=3
font=ImageFont.truetype(font_path,12*scale)
mono=ImageFont.truetype(mono_path,10*scale)
meta={}
for slug,label,mark,accent in badges:
    # Render transparent, high-DPI source at physical display size ~32px.
    text_width=round(font.getlength(label)/scale)
    w=13+21+8+text_width+13
    h=32
    im=Image.new("RGBA",(w*scale,h*scale),(0,0,0,0)); d=ImageDraw.Draw(im)
    def xy(box): return tuple(round(i*scale) for i in box)
    d.rounded_rectangle(xy((.5,.5,w-.5,h-.5)),radius=8*scale,fill="#121c28",outline="#364456",width=scale)
    d.rounded_rectangle(xy((7,6,28,26)),radius=5*scale,fill="#283747")
    d.text((17.5*scale,16*scale),mark,font=mono,fill=accent,anchor="mm")
    d.text((37*scale,16*scale),label,font=font,fill="#f0f5fb",anchor="lm")
    im.save(assets/f"{slug}.png",optimize=True)
    meta[slug]={"text":label,"width":w,"height":h}
(root/'extras'/'stack-badge-sizes.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False)+"\n")
print('Generated',len(badges),'local badges')
