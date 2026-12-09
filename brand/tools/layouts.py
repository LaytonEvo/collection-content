import sys,os,json
out=sys.argv[1]
base='''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="fonts/local.css"><link rel="stylesheet" href="tokens.css"><style>
*{margin:0;box-sizing:border-box}body{width:%(W)dpx;height:%(H)dpx;position:relative;overflow:hidden;font-family:var(--font-sans)}
.m{position:absolute;top:%(M)dpx;left:%(M)dpx;width:%(K)dpx;height:%(K)dpx;border-radius:%(KR)dpx;background:var(--evo-green);color:#fff;display:grid;place-items:center;font:700 %(KF)dpx var(--font-display);letter-spacing:-.02em;z-index:2}
.m.inv{background:#fff;color:var(--evo-green)}
.d{font-family:var(--font-display);font-weight:750;letter-spacing:-.035em}
.k{font-weight:700;color:var(--evo-fern)}
%(css)s</style></head><body>%(body)s</body></html>'''
def page(name,W,H,css,body):
    port=H>W; M=64 if port else 48; K=96 if port else 72
    open(os.path.join(out,name+'.html'),'w').write(base%dict(W=W,H=H,M=M,K=K,KR=round(K*.26),KF=round(K*.41),css=css,body=body))
    return (name,W,H)
def photo(name,W,H,img,k,h,s):
    if H>W:
        css=f'''body{{background:var(--evo-green);color:#fff}}.img{{position:absolute;left:0;right:0;top:0;height:900px;background:url({img}) 50% 55%/cover}}
.bd{{position:absolute;left:0;right:0;top:900px;bottom:0;padding:0 64px;display:flex;flex-direction:column;justify-content:center}}
.k{{font-size:30px}}h1{{font-size:92px;line-height:1.02;margin-top:14px}}.s{{font-size:32px;line-height:1.4;margin-top:22px}}'''
    else:
        css=f'''body{{background:var(--evo-green);color:#fff}}.img{{position:absolute;left:0;top:0;bottom:0;width:640px;background:url({img}) 70% 60%/cover}}
.bd{{position:absolute;left:640px;right:0;top:0;bottom:0;padding:0 48px;display:flex;flex-direction:column;justify-content:center}}
.k{{font-size:22px}}h1{{font-size:64px;line-height:1.03;margin-top:10px}}.s{{font-size:24px;line-height:1.4;margin-top:18px}}'''
    return page(name,W,H,css,f'<div class="img"></div><span class="m">EG</span><div class="bd"><p class="k">{k}</p><h1 class="d">{h}</h1><p class="s">{s}</p></div>')
def statement(name,W,H,k,h,s):
    port=H>W; m=64 if port else 48
    css=f'''body{{background:var(--evo-green);color:#fff}}.t{{position:absolute;left:{m}px;right:{m}px;bottom:{m+16}px}}
.k{{font-size:{34 if port else 24}px}}h1{{font-size:{128 if port else 84}px;line-height:1;margin-top:{18 if port else 10}px;max-width:{952 if port else 900}px}}.s{{font-size:{36 if port else 26}px;line-height:1.4;margin-top:{32 if port else 20}px}}'''
    return page(name,W,H,css,f'<span class="m inv">EG</span><div class="t"><p class="k">{k}</p><h1 class="d">{h}</h1><p class="s">{s}</p></div>')
def product(name,W,H,img,brand,title,price,was):
    port=H>W
    pr=f'<span style="color:var(--evo-sale)">{price}</span> <s class="w">{was}</s>' if was else price
    if port:
        css=f'''body{{background:#fff;color:var(--evo-ink)}}.tile{{position:absolute;left:64px;right:64px;top:196px;height:760px;border-radius:48px;background:var(--evo-surface);padding:30px}}
.tile img{{width:100%;height:100%;object-fit:contain;mix-blend-mode:multiply}}.t{{position:absolute;left:64px;right:64px;bottom:64px}}
.v{{font-weight:700;font-size:34px;color:var(--evo-text)}}.n{{font-size:76px;line-height:1.05;margin-top:6px}}.p{{font-size:64px;margin-top:14px;letter-spacing:0}}.w{{font-family:var(--font-sans);font-weight:400;font-size:36px;color:var(--evo-text);letter-spacing:0}}'''
    else:
        th=H-96
        css=f'''body{{background:#fff;color:var(--evo-ink)}}.tile{{position:absolute;right:48px;top:48px;width:{th}px;height:{th}px;border-radius:40px;background:var(--evo-surface);padding:24px}}
.tile img{{width:100%;height:100%;object-fit:contain;mix-blend-mode:multiply}}.t{{position:absolute;left:48px;width:{W-th-144}px;bottom:56px}}
.v{{font-weight:700;font-size:26px;color:var(--evo-text)}}.n{{font-size:60px;line-height:1.05;margin-top:6px}}.p{{font-size:48px;margin-top:12px;letter-spacing:0}}.w{{font-family:var(--font-sans);font-weight:400;font-size:28px;color:var(--evo-text);letter-spacing:0}}'''
    return page(name,W,H,css,f'<span class="m">EG</span><div class="tile"><img src="{img}"></div><div class="t"><p class="v">{brand}</p><p class="n d">{title}</p><p class="p d">{pr}</p></div>')
SIZES={'instagram':(1080,1350),'facebook':(1200,630),'email':(1200,600)}

def write_jobs(jobs):
    json.dump(jobs,open(os.path.join(out,'jobs.json'),'w'))

# Example (run as: python3 layouts.py <build-dir>, with tokens.css, fonts/ and the images in <build-dir>):
#   jobs=[]
#   for ch,(W,H) in SIZES.items():
#       jobs.append(photo(f'winter-gloves-{ch}',W,H,'hero.jpg','Winter glove guide','Thermal, rain or mitts?','Which glove for which winter round.'))
#   write_jobs(jobs)
# then: mkdir <build-dir>/out && node render.js <build-dir>
