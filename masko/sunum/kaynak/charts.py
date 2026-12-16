INK='#17222D'; MUT='#4C5863'; ACC='#B5561F'; GRAY='#B9B4A9'; LINE='#CFCBC1'
PAL=['#2F6CA8','#C2622A','#1E9A86','#C99A1E','#8B5FB0']
def tr(x,d=1):
  s=f"{x:,.{d}f}"; return s.replace(',','X').replace('.',',').replace('X','.')
def esc(s): return s.replace('&','&amp;').replace('<','&lt;')
def hbar(items,W=1664,lw=440,vmax=None,bh=40,gap=18,fs=26,fmt=lambda v:str(v),label='bar chart',colors=None,tc=None):
  tc=tc or INK
  vmax=vmax or max(v for _,v in items)
  bw=W-lw-150
  H=len(items)*(bh+gap)-gap
  o=[f'<svg aria-label="{esc(label)}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="font-family:Inter,Arial,sans-serif">']
  for i,(n,v) in enumerate(items):
    y=i*(bh+gap); c=colors[i] if colors else INK
    w=max(4,bw*v/vmax)
    o.append(f'<text x="{lw-20}" y="{y+bh/2+9}" font-size="{fs}" text-anchor="end" fill="{tc}">{esc(n)}</text>')
    o.append(f'<rect x="{lw}" y="{y}" width="{w:.1f}" height="{bh}" rx="4" fill="{c}"/>')
    o.append(f'<text x="{lw+w+14:.1f}" y="{y+bh/2+9}" font-size="{fs}" font-weight="600" fill="{tc}">{esc(fmt(v))}</text>')
  o.append('</svg>'); return ''.join(o)
