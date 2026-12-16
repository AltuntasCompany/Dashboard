import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from budget import *
from charts import *
D='/tmp/claude-0/s/559737467879/scratchpad/deck/project'
S=D+'/slides'
for f in os.listdir(S): os.remove(os.path.join(S,f))
slides=[]
def foot(src): return f'<div class="foot"><p class="src">{src}</p><p class="pg"></p></div>'
def add(id, body, cls='', notes='', src='', extra=''):
  c=f' class="{cls}"' if cls else ''
  html=f'<section id="{id}"{c}{extra}>\n{body}\n{foot(src) if src is not None else ""}\n<aside>{notes}</aside>\n</section>\n'
  open(f'{S}/{id}.html','w').write(html); slides.append(id)
M=lambda x: tr(x,1)

# ---------- CSS
css=r''':root{--ink:#17222D;--ink-2:#22303D;--paper:#F6F5F1;--stone:#ECE9E1;--accent:#B5561F;--accent-2:#E8A273;--accent-soft:#F3E2D5;--muted:#4C5863;--line:#CFCBC1;--navy-text:#C9D3DC;--c1:#2F6CA8;--c2:#C2622A;--c3:#1E9A86;--c4:#C99A1E;--c5:#8B5FB0}
body{font-family:'Inter',Arial,sans-serif;color:var(--ink)}
section{counter-increment:page;background:var(--paper);color:var(--ink);padding:120px 128px 160px;box-sizing:border-box;display:flex;flex-direction:column;gap:32px}
section.alt{background:var(--stone)}
section.dark{background:var(--ink);color:var(--paper)}
section.accent{background:var(--accent);color:#FBF3EC}
h1,h2,h3{font-family:'Space Grotesk',Arial,sans-serif;margin:0}
h1{font-size:112px;font-weight:700;line-height:1.02;letter-spacing:-2px}
h2{font-size:56px;font-weight:600;line-height:1.1;letter-spacing:-1px;max-width:1600px}
h3{font-size:34px;font-weight:600;line-height:1.2}
p{margin:0;font-size:28px;line-height:1.4}
.eyebrow{font-family:'Space Grotesk',Arial,sans-serif;font-size:24px;font-weight:600;letter-spacing:3px;text-transform:uppercase;color:var(--accent)}
.dark .eyebrow{color:var(--accent-2)}
.accent .eyebrow{color:#FBE3D2}
.lead{font-size:30px;color:var(--muted);max-width:1480px}
.dark .lead{color:var(--navy-text)}
.small{font-size:24px;color:var(--muted);line-height:1.4}
.dark .small{color:var(--navy-text)}
.foot{position:absolute;left:128px;bottom:56px;width:1664px;display:flex;justify-content:space-between;align-items:flex-end;gap:48px;border-top:2px solid var(--line);padding-top:16px}
.dark .foot{border-top-color:#33475A}
.accent .foot{border-top-color:#D98A5C}
.foot p{font-size:24px;color:var(--muted);line-height:1.3}
.dark .foot p{color:var(--navy-text)}
.accent .foot p{color:#FBE3D2}
.foot .src{max-width:1500px}
.pg::after{content:counter(page)}
.row{display:flex;gap:32px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:24px}
.grid5{display:grid;grid-template-columns:repeat(5,1fr);gap:20px}
.card{background:#FCFBF8;border:2px solid var(--line);border-radius:14px;padding:28px;display:flex;flex-direction:column;gap:12px}
.alt .card{background:var(--paper)}
.dark .card{background:var(--ink-2);border-color:#33475A}
.card .tx{font-size:26px;line-height:1.35;color:var(--muted)}
.dark .card .tx{color:var(--navy-text)}
.card .tag{font-size:24px;font-weight:600;color:var(--accent);letter-spacing:.5px}
.dark .card .tag{color:var(--accent-2)}
.card.hi{border-color:var(--accent);background:var(--accent-soft)}
.card.hi .tx{color:var(--ink)}
.num{font-family:'Space Grotesk',Arial,sans-serif;font-size:88px;font-weight:700;line-height:1;color:var(--ink);letter-spacing:-1px}
.num.s{font-size:64px}
.dark .num{color:var(--paper)}
.num.acc{color:var(--accent)}
.dark .num.acc{color:var(--accent-2)}
.accent .num{color:#FFF8F2}
.kpi{display:flex;flex-direction:column;gap:10px;border-top:4px solid var(--ink);padding-top:20px}
.kpi .tx{font-size:26px;color:var(--muted);line-height:1.3}
.dark .kpi{border-top-color:var(--accent-2)}
.dark .kpi .tx{color:var(--navy-text)}
.accent .kpi{border-top-color:#FBE3D2}
.accent .kpi .tx{color:#FBE3D2}
table.t{font-size:26px;width:1664px;border-collapse:collapse;color:var(--ink)}
table.t th{text-align:left;font-size:24px;font-weight:600;color:var(--muted);padding:12px 16px 12px 0;border-bottom:3px solid var(--ink)}
table.t td{padding:13px 16px 13px 0;border-bottom:1px solid var(--line);vertical-align:top;line-height:1.3}
table.t tr:last-child td{border-bottom:none}
table.t .r{text-align:right}
table.t .tot td{font-weight:700;border-top:3px solid var(--ink)}
.hl{color:var(--accent);font-weight:600}
.dark .hl{color:var(--accent-2)}
.pill{font-size:24px;font-weight:600;background:var(--accent-soft);color:#7A3812;border-radius:999px;padding:6px 18px;align-self:flex-start}
.spacer{flex:1}
.bar{height:10px;background:var(--accent);width:160px;border-radius:5px}
.legend{display:flex;gap:36px;flex-wrap:wrap}
.legend p{font-size:24px;color:var(--muted);display:flex;align-items:center;gap:10px}
.sw{display:inline-block;width:22px;height:22px;border-radius:4px}
.gantt{display:grid;grid-template-columns:400px repeat(12,1fr);row-gap:14px;column-gap:4px;align-items:center}
.gantt .gl{font-size:24px;font-weight:600;color:var(--ink)}
.gantt .gh{font-size:24px;color:var(--muted);text-align:center;border-bottom:2px solid var(--line);padding-bottom:8px}
.gantt .gb{height:40px;border-radius:6px;background:var(--c1);display:flex;align-items:center;padding-left:14px}
.gantt .gb p{font-size:24px;color:#FFFFFF;white-space:nowrap}
.gantt .gb.o{background:var(--c2)}
.gantt .gb.g{background:var(--c3)}
.gantt .gb.y{background:var(--c4)}
.gantt .gb.y p{color:var(--ink)}
.gantt .gb.v{background:var(--c5)}
.fade-in{animation:rise .6s ease-out both;animation-delay:calc(var(--i,0) * 110ms)}
@keyframes rise{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:translateY(0)}}
'''
open(D+'/deck.css','w').write(css)

# ---------- 1 cover
add('cover', f'''<div class="row" style="justify-content:space-between;align-items:flex-start"><p class="eyebrow">MASKO Yönetim Kurulu · Proje önerisi · Aralık 2026</p><p class="small">2027–2029</p></div>
<div class="spacer"></div>
<div class="bar fade-in"></div>
<h1 class="fade-in" style="--i:1;max-width:1500px">MASKO Dijital Liman</h1>
<p class="lead fade-in" style="--i:2;font-size:36px;max-width:1400px">406 firmanın ürünlerini dünyada bulunur, görülür ve satın alınır kılan ortak dijital altyapı: üç yıl, {M(T)} milyon TL, kamu ve AB destekleriyle.</p>
<div class="spacer"></div>
<div class="grid4 fade-in" style="--i:3">
<div class="kpi"><p class="num s">406</p><p class="tx">firma taranarak ölçüldü</p></div>
<div class="kpi"><p class="num s">%37</p><p class="tx">firmanın çalışan sitesi yok</p></div>
<div class="kpi"><p class="num s">{M(T)} M TL</p><p class="tx">3 yıllık yatırım (2026 fiyatlarıyla)</p></div>
<div class="kpi"><p class="num s">%{round((T-masko2)/T*100)}</p><p class="tx">hedeflenen dış finansman payı</p></div>
</div>
<div class="row fade-in" style="--i:4;gap:96px">
<div><p class="small">Proje sahibi</p><p style="font-size:30px;font-weight:600">MASKO Mobilya Kenti</p></div>
<div><p class="small">Uygulama yüklenicisi</p><p style="font-size:30px;font-weight:600">Kolomp Agency</p></div>
</div>''', cls='dark', src=None, extra=' data-transition="fade"',
 notes='Açılış. Bu bir dijital pazarlama kampanyası değil; MASKO\'nun 406 firması için ortak bir altyapı yatırımı. Rakamların tamamı 2026 piyasa fiyatlarıyla, KDV hariç hesaplandı ve her slaytta kaynak var. Proje sahibi MASKO, uygulayıcı Kolomp Agency.')

# ---------- 2 ozet
add('ozet', f'''<p class="eyebrow">Yönetici özeti</p>
<h2 class="fade-in">MASKO'nun fiziksel gücü var, dijital vitrini yok. Üç yılda ortak altyapıyla bu açığı kapatıyoruz.</h2>
<div class="grid4 fade-in" style="--i:1">
<div class="card"><span class="tag">Sorun</span><p class="num s">150</p><p class="tx">firmanın çalışan sitesi yok. Sitesi olanların yalnızca %12'si Arapça, %10'u 3D/AR sunuyor.</p></div>
<div class="card"><span class="tag">Pazar</span><p class="num s">−%16,6</p><p class="tx">Irak pazarında 2026'nın ilk 8 ayındaki gerileme. Yeni pazara dijitalden ulaşmak zorunlu.</p></div>
<div class="card"><span class="tag">Yatırım</span><p class="num s">{M(T)} M TL</p><p class="tx">3 yıl, 2026 fiyatları, KDV hariç. Yaklaşık €{tr(T/EUR,2)} milyon.</p></div>
<div class="card hi"><span class="tag">MASKO öz kaynağı</span><p class="num s">{M(masko2)} M TL</p><p class="tx">UR-GE, firma katkısı, üyelik, İSTKA ve AB fonlarıyla (yatırımın %{round(masko2/T*100)}'i).</p></div>
</div>
<div class="card fade-in" style="--i:2;flex-direction:row;gap:48px;align-items:center"><span class="tag" style="white-space:nowrap">Kuruldan istenen</span><p class="tx" style="color:var(--ink)">1) Projenin onayı ve Kolomp Agency ile sözleşme · 2) {tr(pilot:=9.05,2)} M TL pilot bütçesi · 3) UR-GE başvurusunun MASKO adına yapılması · 4) Proje sponsoru ve 30 pilot firma çağrısı</p></div>''',
 src='Kaynak: masko.com.tr rehberindeki 406 firmanın taraması (2 Aralık 2026); Dünya Gazetesi (Irak, 8 ay); bütçe modeli (bu sunum, s. 17–21).',
 notes='Dört rakam: sorunun boyutu, pazarın baskısı, yatırım ve MASKO\'nun kendi cebinden çıkacak tutar. Kurulun onaylayacağı dört karar en sonda tekrar geliyor.')

# ---------- 3 tarama (site durumu)
items=[('Çalışan web sitesi',256),('Sitesi yok',59),('Site hata veriyor',43),('Alan adı artık çözülmüyor',33),('Yalnızca sosyal medya linki',7),('Park edilmiş alan adı',4),('MASKO profiline yönleniyor',3),('Pazaryeri mağazası',1)]
cols=[INK]+[ACC]*7
add('tarama', f'''<p class="eyebrow">5N1K · Neden · Bugünkü durum</p>
<h2 class="fade-in">406 firmanın 150'sinin çalışan bir web sitesi yok</h2>
<div class="row fade-in" style="--i:1;gap:64px;align-items:center">
<div style="width:1150px">{hbar(items,W=1150,lw=440,fmt=lambda v:str(v),label='406 firmanın web sitesi durumu',colors=cols,bh=38,gap=16)}</div>
<div style="display:flex;flex-direction:column;gap:24px;width:450px">
<div class="kpi"><p class="num acc">%37</p><p class="tx">yabancı alıcı firmayı arattığında çalışan bir site bulamıyor</p></div>
<div class="kpi"><p class="num s">33</p><p class="tx">firmanın alan adı süresi dolmuş ya da silinmiş; ziyaretçi hata görüyor</p></div>
</div></div>''',
 src='Kaynak: masko.com.tr/firmalar rehberindeki 406 firma; beyan edilen 347 adresin erişim, HTTPS ve DNS taraması (2 Aralık 2026).',
 notes='Turuncu çubukların toplamı 150. Hata veren ve alan adı düşen 76 site, firmaların bir zamanlar yatırım yapıp sonra bıraktığını gösteriyor: sorun para değil, sürdürülebilir bir modelin yokluğu.')

# ---------- 4 yetenek
items=[('Analitik (GA / GTM)',78),('E-ticaret / sepet',47),('WhatsApp',46),('Çok dilli',40),('Fiyat gösteriyor',28),('Meta pikseli',25),('Arapça',12),('3D / AR',10),('Randevu',9),('Canlı destek',9),('Google yorumları',4)]
cols=[INK if v>12 else ACC for _,v in items]
add('yetenek', f'''<p class="eyebrow">5N1K · Neden · Çalışan sitelerde ne var?</p>
<h2 class="fade-in">Siteler var ama ihracat ve satış için gereken araçlar eksik</h2>
<div class="row fade-in" style="--i:1;gap:56px;align-items:flex-start">
<div style="width:1100px">{hbar(items,W=1100,lw=330,vmax=100,fmt=lambda v:'%'+str(v),label='Çalışan 256 sitede özelliklerin oranı',colors=cols,bh=34,gap=14)}</div>
<div style="display:flex;flex-direction:column;gap:22px;width:500px">
<div class="card hi"><span class="tag">En büyük açık</span><p class="tx">En büyük pazar Irak ve Körfez olmasına rağmen Arapça içerik yalnızca %12.</p></div>
<div class="card"><span class="tag">Ölçülemeyen reklam</span><p class="tx">Sitelerin %75'inde Meta pikseli yok; yeniden hedefleme yapılamıyor.</p></div>
<div class="card"><span class="tag">Güven</span><p class="tx">Google yorumu gösteren site %4; LinkedIn hesabı olan firma 1.</p></div>
</div></div>''',
 src='Kaynak: çalışan 256 sitenin kaynak kodu taraması (2 Aralık 2026). Turuncu: %12 ve altı.',
 notes='Oranlar çalışan 256 site üzerinden. Tüm 406 firma üzerinden bakınca analitik %49, reklam pikseli %16. Turuncu çubuklar, global örneklerde standart olan ama MASKO\'da neredeyse hiç olmayan yetenekler.')

# ---------- 5 sektor
items=[('Ev mobilyası',194),('Ofis ve proje',48),('Halı, perde, tekstil',35),('Bebek ve genç odası',31),('Bahçe',21),('Yatak',18),('Dekorasyon',16),('Mutfak, banyo, dolap',16),('Aydınlatma',15),('Hizmet',10),('Belirsiz',2)]
cols=[ACC]+[INK]*10
add('sektor', f'''<p class="eyebrow">5N1K · Neden · Kim var?</p>
<h2 class="fade-in">Firmaların yarısı ev mobilyası; ofis ve proje firmaları B2B'de görünmez</h2>
<div class="row fade-in" style="--i:1;gap:56px;align-items:flex-start">
<div style="width:1100px">{hbar(items,W=1100,lw=330,fmt=lambda v:str(v),label='406 firmanın sektör dağılımı',colors=cols,bh=34,gap=14)}</div>
<div style="display:flex;flex-direction:column;gap:22px;width:500px">
<div class="kpi"><p class="num acc">%47,8</p><p class="tx">ev mobilyası: tüketiciye ve yurt dışı perakendeciye vitrin şart</p></div>
<div class="kpi"><p class="num s">48 → 1</p><p class="tx">48 ofis ve proje firmasından yalnızca birinin LinkedIn hesabı var; mimar ve otel projeleri bu kanaldan geliyor</p></div>
</div></div>''',
 src='Kaynak: masko.com.tr profil kategorileri ve firma adlarıyla kural tabanlı sınıflandırma (406 firma, 2 Aralık 2026).',
 notes='Dijital Liman tek tip bir paket değil: ev mobilyasında tüketici vitrini ve 3D, ofis ve projede CAD kütüphanesi ve LinkedIn öne çıkıyor.')

# ---------- 6 pazar
items=[('Irak',898.1),('Birleşik Krallık',400.1),('ABD',379.5)]
add('pazar', f'''<p class="eyebrow">5N1K · Neden şimdi · İhracat</p>
<h2 class="fade-in">İhracat yerinde sayıyor, en büyük pazar Irak geriliyor</h2>
<div class="grid3 fade-in" style="--i:1">
<div class="kpi"><p class="num">3,6 Mr $</p><p class="tx">mobilya ihracatı, Ocak–Ekim 2026 (2025 tamamı: 4,6 Mr $; hedef: 5 Mr $)</p></div>
<div class="kpi"><p class="num">−%1,8</p><p class="tx">mobilya, kâğıt ve orman ürünleri ihracatı, Ocak–Kasım 2026: 7,1 Mr $</p></div>
<div class="kpi"><p class="num acc">−%16,6</p><p class="tx">Irak'a ihracat, ilk 8 ay (2025'te aynı dönem 743,9 M $)</p></div>
</div>
<div class="row fade-in" style="--i:2;gap:56px;align-items:center">
<div style="width:1000px"><p class="small" style="margin-bottom:14px">En büyük üç pazar, Ocak–Kasım 2026 (milyon $, geniş sektör)</p>{hbar(items,W=1000,lw=260,fmt=lambda v:tr(v,1),label='En büyük üç ihracat pazarı',colors=[ACC,INK,INK],bh=44,gap=18)}</div>
<div class="card hi" style="width:600px"><span class="tag">Irak'ta rekabet</span><p class="tx">Irak'ın mobilya ithalatında Çin %52, Türkiye %41 paya sahip. Alıcı ürünü önce çevrimiçi karşılaştırıyor.</p></div>
</div>''',
 src='Kaynak: Anadolu Ajansı / İstanbul Ticaret Gazetesi (Ocak–Ekim 2026); Dünya Gazetesi (Ocak–Kasım 2026, pazarlar, Irak payları); Dünya Gazetesi (Irak 8 ay).',
 notes='İki farklı tanım var: yalnızca mobilya (3,6 milyar dolar) ve mobilya-kâğıt-orman ürünleri kümesi (7,1 milyar dolar). Pazar sıralaması geniş kümeye ait. Mesaj: Irak\'taki kaybı İngiltere, ABD ve Körfez telafi edecekse, bu alıcılara dijitalden ulaşmak gerekiyor.')

# ---------- 7 dijital pazar
add('dijital-pazar', f'''<p class="eyebrow">5N1K · Neden şimdi · Alıcı davranışı</p>
<h2 class="fade-in">Mobilya alıcısı çevrimiçine geçti; MASKO orada görünmüyor</h2>
<div class="grid4 fade-in" style="--i:1">
<div class="kpi"><p class="num s">4,57 tr TL</p><p class="tx">Türkiye e-ticaret hacmi 2025 (+%52,2; 115,4 Mr $)</p></div>
<div class="kpi"><p class="num s">%30–35</p><p class="tx">dünyada mobilya ve ev eşyası satışlarının çevrimiçi payı (2025)</p></div>
<div class="kpi"><p class="num s">%20–25</p><p class="tx">ABD'de mobilyanın çevrimiçi payı (2025)</p></div>
<div class="kpi"><p class="num s">%66,8</p><p class="tx">çevrimiçi mobilya satışlarında pazaryerlerinin payı (2025)</p></div>
</div>
<div class="grid2 fade-in" style="--i:2">
<div class="card"><span class="tag">Ne anlama geliyor?</span><p class="tx">Alıcının üçte biri satın almayı çevrimiçi tamamlıyor; geri kalanı da mağazaya gelmeden önce internette araştırıyor.</p></div>
<div class="card hi"><span class="tag">MASKO için</span><p class="tx">Tek tek firmaların pazaryerinde kaybolması yerine, MASKO markası altında ortak ve ölçülebilir bir vitrin.</p></div>
</div>''',
 src='Kaynak: Ticaret Bakanlığı, Türkiye\'de E-Ticaretin Görünümü 2025; ECDB (mobilya ve ev eşyası, ABD); Mordor Intelligence (pazaryeri payı).',
 notes='Küresel paylar farklı kuruluşların farklı tanımlarına dayanıyor; aralık olarak verildi. Türkiye rakamı resmi Bakanlık verisi.')

# ---------- 8 tr-bench
add('tr-bench', '''<p class="eyebrow">Benchmark · Türkiye</p>
<h2 class="fade-in">Türkiye'de hiçbir mobilya merkezinin ortak dijital platformu yok</h2>
<table class="t fade-in" style="--i:1">
<tr><th style="width:360px">Merkez</th><th>Dijitalde ne yapıyor?</th><th style="width:300px">Ortak platform</th></tr>
<tr><td><b>Modoko</b> · İstanbul</td><td>Çok dilli kurumsal site; mobilya AVM projesi</td><td>Yok</td></tr>
<tr><td><b>İnegöl / MODEF</b></td><td>Tafex: ~200 firmanın dijital ve fiziksel pazarlaması, ortak depo, yurt dışı showroom</td><td>Kısmi, fuar odaklı</td></tr>
<tr><td><b>Ankara Siteler</b></td><td>Mamak'ta ortak fiziksel showroom</td><td>Yok</td></tr>
<tr><td><b>Ticaret Bakanlığı</b></td><td>E-Ticaret Güçlendirme Projesi (esnaf ve KOBİ); e-ihracat destekleri</td><td>Destek programı</td></tr>
<tr><td><b>MASKO</b> · bugün</td><td>Firma rehberi (masko.com.tr); firmaların %37'sinin çalışan sitesi yok</td><td>Yok</td></tr>
</table>
<div class="card hi fade-in" style="--i:2"><span class="tag">Fırsat</span><p class="tx">İlk ortak dijital platformu kuran merkez, yabancı alıcı için "Türk mobilyası" aramasının adresi olur. MASKO bu konuma ilk geçen olabilir.</p></div>''',
 src='Kaynak: merkezlerin web siteleri ve basın haberleri (Aralık 2026 taraması); Ticaret Bakanlığı.',
 notes='İnegöl ihracat rakamlarında kaynaklar çeliştiği için sayı vermedik. Modoko AVM haberinin tarihi belirsiz.')

# ---------- 9 global-bench
add('global-bench', '''<p class="eyebrow">Benchmark · Dünya</p>
<h2 class="fade-in">Dünyada kazanan mobilya merkezleri firmaları merkez markasıyla dijitale taşıyor</h2>
<table class="t fade-in" style="--i:1">
<tr><th style="width:420px">Örnek</th><th>Ne yapıyor?</th><th style="width:400px">MASKO'ya dersi</th></tr>
<tr><td><b>High Point Market</b> · ABD</td><td>180 bina tek uygulamada; kategori, stil ve fiyat filtresi</td><td>Ortak portal ve harita</td></tr>
<tr><td><b>Las Vegas Market + Juniper</b></td><td>Fuar dışında yıl boyu dijital B2B sipariş</td><td>365 gün açık toptan kanal</td></tr>
<tr><td><b>Nankang</b> · Çin</td><td>10.000+ üretici Douyin'de canlı yayınla satıyor</td><td>Canlı yayın stüdyosu</td></tr>
<tr><td><b>IKEA Kreativ, Wayfair Muse</b></td><td>Ürünü kendi odanda gör; yapay zekâ ile tasarla</td><td>3D ve AR katalog</td></tr>
<tr><td><b>Shopify 3D verisi</b></td><td>3D içerikli ürünlerde %94'e varan dönüşüm artışı (Shopify'ın kendi verisi)</td><td>3D yatırımının getirisi</td></tr>
<tr><td><b>Steelcase, Herman Miller</b></td><td>Mimarlara CAD ve BIM kütüphanesi</td><td>Proje B2B vitrini</td></tr>
<tr><td><b>RH</b> · ABD</td><td>Yıllık 200 $ üyelik ve tasarım hizmeti</td><td>Kademeli üyelik modeli</td></tr>
</table>''', cls='alt',
 src='Kaynak: şirketlerin kendi yayınları ve sektör basını (Aralık 2026 taraması).',
 notes='Shopify rakamı bağımsız araştırma değil, Shopify\'ın kendi verisi; öyle sunulmalı. Ortak ders: merkez markası trafiği getiriyor, firmalar altyapıyı paylaşıyor.')

# ---------- 10 ne
add('ne', '''<p class="eyebrow">5N1K · Ne</p>
<h2 class="fade-in">MASKO Dijital Liman: beş sütun, tek altyapı</h2>
<div class="grid5 fade-in" style="--i:1">
<div class="card"><span class="tag">1 · Bulunabilirlik</span><p class="tx">Ortak portal, Google İşletme, her firmaya çalışan vitrin, 70 boş profilin doldurulması</p></div>
<div class="card"><span class="tag">2 · Deneyim</span><p class="tx">İçerik stüdyosu, profesyonel fotoğraf, 3D model ve AR ile "odanda gör"</p></div>
<div class="card"><span class="tag">3 · İhracat</span><p class="tx">Arapça ve İngilizce katalog, yurt dışı reklam, alım heyetleri, sanal B2B</p></div>
<div class="card"><span class="tag">4 · Proje B2B</span><p class="tx">Mimar ve otel projeleri için CAD kütüphanesi, LinkedIn, Proje Vitrini</p></div>
<div class="card"><span class="tag">5 · Veri ve güven</span><p class="tx">Ortak ölçüm, yorum toplama, KVKK uyumlu çerez onayı, pazar paneli</p></div>
</div>
<div class="grid5 fade-in" style="--i:2">
<p class="small">Açık: %37 sitesiz</p><p class="small">Açık: %10 3D/AR</p><p class="small">Açık: %12 Arapça</p><p class="small">Açık: 1 LinkedIn</p><p class="small">Açık: %4 yorum</p>
</div>
<p class="lead fade-in" style="--i:3">Firmalar kendi markalarını korur; MASKO markası trafiği getirir, altyapıyı paylaştırır.</p>''',
 src='Kaynak: açık oranları 2 Aralık 2026 taramasından.',
 notes='Her sütun taramada bulunan bir açığa karşılık geliyor. Alt satır, sütunun kapatacağı açık.')

# ---------- 11 kim
add('kim', '''<p class="eyebrow">5N1K · Kim</p>
<h2 class="fade-in">Roller: MASKO sahip, Kolomp Agency uygular, firmalar katılır</h2>
<div class="grid3 fade-in" style="--i:1">
<div class="card hi"><span class="tag">Proje sahibi</span><h3>MASKO Yönetimi</h3><p class="tx">Onay ve bütçe; UR-GE başvurusu (işbirliği kuruluşu olarak); marka, alan adı ve veri sahipliği; firmalara çağrı</p></div>
<div class="card"><span class="tag">Uygulama yüklenicisi</span><h3>Kolomp Agency</h3><p class="tx">Portal ve vitrin siteleri, içerik ve 3D üretimi, reklam ve ölçüm, proje yönetimi ve üç aylık raporlama</p></div>
<div class="card"><span class="tag">Katılımcılar</span><h3>MASKO firmaları</h3><p class="tx">Ürün ve fiyat bilgisi, çekim erişimi, paket katkı payı ve üyelik; kendi KOSGEB ve e-ihracat başvuruları</p></div>
</div>
<div class="grid2 fade-in" style="--i:2">
<div class="card"><span class="tag">Yönlendirme Kurulu</span><p class="tx">Yönetim kurulundan 1 sponsor üye, 2 firma temsilcisi, Kolomp proje müdürü. Ayda bir toplanır, KPI'ları izler.</p></div>
<div class="card"><span class="tag">Fon ve çözüm ortakları</span><p class="tx">Ticaret Bakanlığı (UR-GE, e-ihracat), KOSGEB, İSTKA, AB programları, ihracatçı birlikleri, üniversiteler.</p></div>
</div>''', cls='alt',
 src='Not: MASKO\'nun UR-GE işbirliği kuruluşu uygunluğu başvuru öncesi Ticaret Bakanlığı ile teyit edilmeli.',
 notes='Karar yetkisi MASKO\'da. Kolomp Agency\'nin kesin kapsamı ve fiyatı sözleşmede netleşecek; bu sunumdaki birim fiyatlar 2026 piyasa ortalamaları.')

# ---------- 12 nasil
add('nasil', '''<p class="eyebrow">5N1K · Nasıl</p>
<h2 class="fade-in">Önce kanıtla, sonra ölçekle: dört adım, üç üyelik paketi</h2>
<div class="grid4 fade-in" style="--i:1">
<div class="kpi"><p class="num s acc">01</p><h3>Pilot</h3><p class="tx">30 gönüllü firma, 90 gün, ölçülen sonuç</p></div>
<div class="kpi"><p class="num s acc">02</p><h3>Standart</h3><p class="tx">Paketler, şablonlar, içerik ve ölçüm kılavuzu</p></div>
<div class="kpi"><p class="num s acc">03</p><h3>Yaygınlaştır</h3><p class="tx">2027'de 150, 2028'de 300, 2029'da 380 firma</p></div>
<div class="kpi"><p class="num s acc">04</p><h3>Ölç ve raporla</h3><p class="tx">Üç ayda bir kurula KPI raporu</p></div>
</div>
<table class="t fade-in" style="--i:2">
<tr><th style="width:320px">Paket (öneri)</th><th>İçerik</th><th class="r" style="width:300px">Aylık üyelik</th></tr>
<tr><td><b>Temel</b></td><td>Portal profili, Google İşletme, ölçüm kurulumu, eğitimler</td><td class="r">2.500 TL</td></tr>
<tr><td><b>Vitrin</b></td><td>Temel + vitrin sitesi, stüdyo çekimi, Arapça ve İngilizce katalog</td><td class="r">4.000 TL</td></tr>
<tr><td><b>İhracat</b></td><td>Vitrin + 3D modeller, yurt dışı reklam, alım heyetleri</td><td class="r">7.500 TL</td></tr>
</table>''',
 src='Not: üyelik gelir modelinde ortalama 3.000 TL (2027), 3.500 TL (2028), 4.000 TL (2029) kullanıldı. Kurulum paketleri için firma bir kez %50 katkı öder.',
 notes='Üyelik, ortak giderleri firmalar arasında paylaştırır. Paket fiyatları pilotta ölçülen maliyete göre son halini alacak.')

# ---------- 13 firma ekonomisi
alone=[('Web sitesi (ajans, başlangıç)',150),('40 ürün stüdyo fotoğrafı',60),('Arapça ve İngilizce içerik',25),('Sosyal medya, 12 ay (medyan)',126)]
at=sum(v for _,v in alone); via=72.5+12*3.5
add('firma-ekonomisi', f'''<p class="eyebrow">5N1K · Nasıl · Firma gözünden</p>
<h2 class="fade-in">Bir firma için: tek başına {tr(at,0)} bin TL, MASKO ile {tr(via,1)} bin TL</h2>
<div class="row fade-in" style="--i:1;gap:56px;align-items:center">
<div style="width:1080px">{hbar([('Tek başına, ilk yıl',at),('MASKO Vitrin paketiyle',via)],W=1080,lw=330,vmax=at*1.12,fmt=lambda v:tr(v,1)+' bin TL',label='Bir firmanın ilk yıl dijital maliyeti',colors=[INK,ACC],bh=70,gap=40,fs=28)}
<table class="t" style="width:1080px;margin-top:36px;font-size:24px">
<tr><th>Tek başına kalemler</th><th class="r">bin TL</th></tr>
{''.join(f'<tr><td>{n}</td><td class="r">{tr(v,0)}</td></tr>' for n,v in alone)}
</table></div>
<div style="display:flex;flex-direction:column;gap:22px;width:520px">
<div class="kpi"><p class="num acc">−%{round((1-via/at)*100)}</p><p class="tx">ilk yıl maliyet farkı</p></div>
<div class="card"><span class="tag">MASKO ile</span><p class="tx">72,5 bin TL tek seferlik katkı (vitrin, fotoğraf, içerik paketinin %50'si) + 12 × 3.500 TL üyelik. Ortak reklam, portal ve ölçüm dahil.</p></div>
</div></div>''', cls='alt',
 src='Kaynak: web tasarım başlangıç fiyatı (Vayes, 2026); stüdyo ürün fotoğrafı 800–2.500 TL/ürün (Emixhas İnegöl rehberi, 2026); sosyal medya yönetimi medyanı ~10.500 TL/ay (Markavinci, Ekim 2026).',
 notes='Tek başına senaryo piyasa fiyatlarının alt-orta bandı; reklam bütçesi dahil değil. Firmalar katkı payını KOSGEB ve e-ihracat destekleriyle de karşılayabilir.')

# ---------- 14 nerede
add('nerede', '''<p class="eyebrow">5N1K · Nerede</p>
<h2 class="fade-in">Fiziksel merkez MASKO'da, vitrin dünyada</h2>
<div class="grid2 fade-in" style="--i:1">
<div class="card"><span class="tag">Fiziksel</span><h3>MASKO Mobilya Kenti, İkitelli</h3><p class="tx">İçerik ve canlı yayın stüdyosu (kurulum + işletme 3 yılda 6,1 M TL). Dijital dönüşüm ofisi: firmaların başvuru, eğitim ve destek noktası. Alım heyetleri ve MASKO Design Week için ortak alanlar.</p></div>
<div class="card"><span class="tag">Dijital</span><h3>Tek portal, üç dil</h3><p class="tx">Türkçe, İngilizce, Arapça ortak portal; Google, Instagram, TikTok, LinkedIn, Pinterest. Alan adı, marka ve veri MASKO'ya ait.</p></div>
</div>
<div class="grid4 fade-in" style="--i:2">
<div class="kpi"><h3>Irak ve Körfez</h3><p class="tx">Arapça katalog, mevcut pazarı koru</p></div>
<div class="kpi"><h3>Birleşik Krallık</h3><p class="tx">2. büyük pazar: 400,1 M $</p></div>
<div class="kpi"><h3>ABD</h3><p class="tx">3. büyük pazar: 379,5 M $</p></div>
<div class="kpi"><h3>AB ve Orta Asya</h3><p class="tx">AB programlarıyla ortak tanıtım</p></div>
</div>''',
 src='Kaynak: pazar büyüklükleri Dünya Gazetesi, Ocak–Kasım 2026 (mobilya, kâğıt ve orman ürünleri).',
 notes='Stüdyo yeri için MASKO\'dan alan tahsisi istenecek. Pazar önceliği ihracat verisine göre.')

# ---------- 15 ne zaman (gantt)
Q=['Ç1','Ç2','Ç3','Ç4']*3
def gb(cls,start,span,txt): return f'<div class="gb {cls}" style="grid-column:{start+1} / span {span}"><p>{txt}</p></div>'
rows=[('Pilot (30 firma)',[gb('o',1,1,'Pilot')]),
('Ortak portal',[gb('',2,3,'TR/EN/AR portal'),gb('',5,4,'B2B sipariş, 3D'),gb('',9,4,'Yapay zekâ asistanı')]),
('Vitrin ve içerik',[gb('g',2,3,'150 firma'),gb('g',5,4,'+150 firma'),gb('g',9,4,'+80 firma')]),
('3D / AR katalog',[gb('y',2,3,'300 ürün'),gb('y',5,4,'2.000 ürün'),gb('y',9,4,'1.500 ürün')]),
('Yurt dışı pazarlama',[gb('v',3,2,'Reklam'),gb('v',5,4,'Alım heyeti, sanal B2B'),gb('v',9,4,'Design Week')]),
('Fon başvuruları',[gb('o',1,2,'UR-GE, KOSGEB'),gb('o',4,3,'İSTKA, AB çağrıları')])]
g='<div class="gantt fade-in" style="--i:1"><div></div>'+''.join(f'<p class="gh">{"<b>"+str(2027+i//4)+"</b> " if i%4==0 else ""}{q}</p>' for i,q in enumerate(Q))
for n,bars in rows:
  g+=f'<p class="gl">{n}</p>'
  # bars must be placed in same grid row: use explicit grid-row
  g+=''.join(bars)
  # fill not needed
g+='</div>'
# assign explicit rows
import re
out='<div class="gantt fade-in" style="--i:1"><div style="grid-row:1;grid-column:1"></div>'+''.join(f'<p class="gh" style="grid-row:1;grid-column:{i+2}">{(str(2027+i//4)+" ") if i%4==0 else ""}{q}</p>' for i,q in enumerate(Q))
for r,(n,bars) in enumerate(rows,start=2):
  out+=f'<p class="gl" style="grid-row:{r};grid-column:1">{n}</p>'
  for b in bars: out+=b.replace('style="grid-column:',f'style="grid-row:{r};grid-column:')
out+='</div>'
add('ne-zaman', f'''<p class="eyebrow">5N1K · Ne zaman</p>
<h2 class="fade-in">Üç yıl, on iki çeyrek: 2027 temel, 2028 ölçek, 2029 liderlik</h2>
{out}
<div class="grid3 fade-in" style="--i:2">
<div class="kpi"><h3>2027 · Temel</h3><p class="tx">{M(tot[0])} M TL · 150 firma yayında</p></div>
<div class="kpi"><h3>2028 · Ölçek</h3><p class="tx">{M(tot[1])} M TL · 300 firma, 2.000 3D ürün</p></div>
<div class="kpi"><h3>2029 · Liderlik</h3><p class="tx">{M(tot[2])} M TL · 380 firma, Design Week</p></div>
</div>''',
 src='Not: her yılın sonunda kurula durum raporu ve sonraki yılın bütçe onayı. Bir sonraki aşama, önceki aşamanın KPI\'larına bağlı.',
 notes='Kritik tarih: KOSGEB imalatta dijitalleşme çağrısının son günü 30 Aralık 2026. UR-GE başvurusu Ocak 2027\'de hazırlanmalı.')

# ---------- 16 pilot
pil=[('Proje yönetimi, 3 ay',0.75),('Portal MVP (TR/EN/AR)',1.8),('30 vitrin sitesi',1.8),('1.200 ürün fotoğrafı',1.8),('100 ürün 3D modeli',0.8),('Arapça ve İngilizce içerik',0.75),('Ölçüm kurulumu',0.45),('Yurt dışı reklam testi',0.9)]
add('pilot', f'''<p class="eyebrow">İlk 90 gün · Ocak–Mart 2027</p>
<h2 class="fade-in">Pilot: 30 firma, {tr(sum(v for _,v in pil),2)} milyon TL, ölçülebilir sonuç</h2>
<div class="row fade-in" style="--i:1;gap:56px;align-items:flex-start">
<div style="width:1000px">{hbar(pil,W=1000,lw=420,fmt=lambda v:tr(v,2)+' M TL',label='Pilot bütçesi kalemleri',colors=['#E8A273']*8,bh=36,gap=14,tc='#F6F5F1')}</div>
<div style="display:flex;flex-direction:column;gap:20px;width:600px">
<div class="card"><span class="tag">Ay 1 · Kurulum</span><p class="tx">Firma seçimi, başlangıç ölçümü, alan adı, portal iskeleti, ölçüm</p></div>
<div class="card"><span class="tag">Ay 2 · İçerik</span><p class="tx">Stüdyo çekimi, profiller, Arapça ve İngilizce metinler, Google İşletme</p></div>
<div class="card"><span class="tag">Ay 3 · Yayın ve ölçüm</span><p class="tx">Portal yayında, reklam testi, sonuç raporu, yaygınlaştırma kararı</p></div>
</div></div>''', cls='dark',
 src=f'Not: pilot bütçesi 2027 bütçesinin içindedir (yaklaşık €{tr(9.05*1000/EUR,0)} bin). Trafik ve talep hedefleri ilk ay ölçülen başlangıç değerine göre konur.',
 notes='Pilot sonunda kurul veriye bakarak yaygınlaştırma kararı verir. Başarı ölçütü: 30 firmanın 30\'unda çalışan site ve ölçüm, portaldan firmalara giden teklif talebi.')

# ---------- 17 birim maliyet
add('birim-maliyet', '''<p class="eyebrow">Bütçe · 2026 piyasa fiyatları</p>
<h2 class="fade-in">Bütçe piyasa fiyatlarından kuruldu: kullanılan birim maliyetler</h2>
<table class="t fade-in" style="--i:1">
<tr><th style="width:520px">Kalem</th><th style="width:460px">2026 piyasa aralığı</th><th style="width:300px">Modelde</th><th>Kaynak</th></tr>
<tr><td>Sosyal medya yönetimi (aylık)</td><td>Giriş medyanı ~10.500 TL; kapsamlı paket 55–100 bin TL</td><td class="hl">90.000 TL</td><td>Markavinci, Vayes</td></tr>
<tr><td>Kurumsal web tasarım</td><td>150.000 TL'den başlıyor</td><td class="hl">60.000 TL/firma*</td><td>Vayes</td></tr>
<tr><td>E-ticaret altyapısı (yıllık)</td><td>IdeaSoft 39.900–49.900 TL; ikas 39.948–55.927 TL</td><td class="hl">Firma öder</td><td>Birfatura, Eticaret Radarı</td></tr>
<tr><td>Stüdyo ürün fotoğrafı</td><td>800–2.500 TL/ürün</td><td class="hl">1.500 TL/ürün</td><td>Emixhas</td></tr>
<tr><td>3D mobilya modeli</td><td>3.000–15.000 TL/ürün; AR'li 200–500 $</td><td class="hl">8.000 TL/ürün</td><td>Armut, Emixhas</td></tr>
<tr><td>Kur varsayımı</td><td>€ = 55,3 TL; $ = 51,2 TL (Aralık 2026)</td><td class="hl">Sabit</td><td>TCMB, piyasa</td></tr>
</table>
<p class="small fade-in" style="--i:2">* Şablonlu toplu kurulum: aynı altyapıyla 380 sitenin kurulması, tek tek ajans fiyatına göre birim maliyeti düşürür. Tüm tutarlar KDV hariç, 2026 fiyatlarıyla; her yıl enflasyonla güncellenir.</p>''', cls='alt',
 src='Kaynak: ajans ve platformların yayımladığı 2026 fiyatları (Markavinci, Vayes, Birfatura, Eticaret Radarı, Emixhas, Armut); kur: Aralık 2026 piyasa.',
 notes='Bunlar Kolomp Agency teklifi değil, piyasa ortalamaları. Teklif geldiğinde aynı tabloyla karşılaştırma yapılmalı.')

# ---------- 18 butce (stacked column chart + table)
G=[('altyapi','Altyapı ve yönetim',PAL[0]),('icerik','Firma içerikleri (site, foto, 3D, dil)',PAL[1]),('pazarlama','Pazarlama ve ihracat',PAL[2]),('destek','Stüdyo, eğitim, %10 yedek',PAL[4])]
W,H=760,600; base=H-50; sc=(base-60)/max(tot); cw=150
sv=[f'<svg aria-label="Yıllara göre bütçe" width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="font-family:Inter,Arial,sans-serif">']
for i,y in enumerate(['2027','2028','2029']):
  x=60+i*240; yy=base
  for k,n,c in G:
    h=grp[k][i]*sc
    sv.append(f'<rect x="{x}" y="{yy-h+1:.1f}" width="{cw}" height="{max(h-2,1):.1f}" rx="3" fill="{c}"/>')
    if h>34: sv.append(f'<text x="{x+cw/2}" y="{yy-h/2+9:.1f}" font-size="24" text-anchor="middle" fill="#FFFFFF" font-weight="600">{M(grp[k][i])}</text>')
    yy-=h
  sv.append(f'<text x="{x+cw/2}" y="{yy-16:.1f}" font-size="30" text-anchor="middle" fill="{INK}" font-weight="700">{M(tot[i])}</text>')
  sv.append(f'<text x="{x+cw/2}" y="{base+38}" font-size="26" text-anchor="middle" fill="{MUT}">{y}</text>')
sv.append(f'<line x1="40" x2="{W-20}" y1="{base}" y2="{base}" stroke="{LINE}" stroke-width="2"/></svg>')
leg=''.join(f'<p><span class="sw" style="background:{c}"></span>{n}</p>' for k,n,c in G)
rowsb=''.join(f'<tr><td>{n}</td><td class="r">{M(sum(grp[k]))}</td><td class="r">%{round(sum(grp[k])/T*100)}</td></tr>' for k,n,c in G)
add('butce', f'''<p class="eyebrow">Bütçe · 2027–2029</p>
<h2 class="fade-in">Üç yılda {M(T)} milyon TL; en büyük kalem firma içerikleri</h2>
<div class="row fade-in" style="--i:1;gap:64px;align-items:flex-start">
<div style="width:{W}px;display:flex;flex-direction:column;gap:16px">{''.join(sv)}<p class="small">milyon TL, 2026 fiyatları, KDV hariç</p></div>
<div style="display:flex;flex-direction:column;gap:24px;width:840px">
<div class="legend" style="flex-direction:column;gap:12px">{leg}</div>
<table class="t" style="width:840px"><tr><th>Grup</th><th class="r">M TL</th><th class="r">Pay</th></tr>{rowsb}<tr class="tot"><td>Toplam</td><td class="r">{M(T)}</td><td class="r">€{tr(T/EUR,2)} M</td></tr></table>
</div></div>''',
 src='Kaynak: bu sunumun bütçe modeli; birim maliyetler s. 17. Ayrıntılı kalem listesi konuşmacı notunda.',
 notes='Kalemler (3 yıl, M TL): '+'; '.join(f'{n}: {M(sum(v))} ({u})' for n,g_,v,u in L)+f'; %10 yedek: {M(sum(res))}. Firma içerikleri grubunun yarısı firma katkısıyla geri döner.')

# ---------- 19 fon-tr
add('fon-tr', '''<p class="eyebrow">Finansman · Türkiye destekleri (2026 tutarları)</p>
<h2 class="fade-in">UR-GE MASKO'ya, KOSGEB ve e-ihracat firmalara</h2>
<table class="t fade-in" style="--i:1;font-size:24px">
<tr><th style="width:330px">Program</th><th style="width:220px">Kim başvurur</th><th style="width:180px">Oran</th><th>2026 üst limit / kapsam</th><th style="width:260px">Durum</th></tr>
<tr><td><b>UR-GE</b> · Ticaret Bakanlığı</td><td>MASKO (işbirliği kuruluşu)</td><td class="hl">%75</td><td>İhtiyaç analizi, eğitim, danışmanlık, tanıtım: proje başına 29,59 M TL. Yurt dışı pazarlama 12,33 M TL; alım heyeti 7,40 M TL; sanal pazarlama 3,94 M TL (program başına, en çok 10)</td><td>3 yıllık proje; Ocak 2027 başvuru</td></tr>
<tr><td><b>E-ihracat destekleri</b></td><td>Firmalar</td><td class="hl">%50, hedef ülkede %70'e kadar</td><td>Dijital reklam, SEO, pazaryeri tanıtımı, pazara giriş raporu. 1 Aralık 2026'dan itibaren firmanın yıllık desteği e-ihracatının %50'siyle sınırlı</td><td>Sürekli</td></tr>
<tr><td><b>KOSGEB KOBİ Dijital Dönüşüm</b></td><td>Firmalar</td><td class="hl">Faiz KOSGEB'den</td><td>1–20 M TL yazılım, donanım, makine kredisi; olgunluk raporu şartı</td><td>Yönerge 11.05.2026</td></tr>
<tr><td><b>KOSGEB 2026/01</b> imalatta dijitalleşme</td><td>İmalatçı firmalar</td><td class="hl">Hibe</td><td>Firma başına 2 M TL'ye kadar</td><td class="hl">Son gün 30.12.2026</td></tr>
<tr><td><b>İSTKA</b> · İstanbul Kalkınma Ajansı</td><td>MASKO / ortaklık</td><td class="hl">Proje bazlı</td><td>2026 programı 300 M TL, proje başına 5–20 M TL (çağrı 04.12.2026'da kapandı)</td><td>2027 çağrısı izlenecek</td></tr>
</table>''',
 src='Kaynak: Ticaret Bakanlığı UR-GE tablosu 06.01.2026 (Youplus, Esnafsesi aktarımıyla); AA, 1 Aralık 2026 e-ihracat düzenlemesi; KOSGEB yönergesi 11.05.2026; İSTKA çağrı ilanı 2026. Tutarlar başvuru öncesi resmi tablolarla teyit edilmeli.',
 notes='UR-GE en büyük kaldıraç: MASKO\'nun kooperatif olarak işbirliği kuruluşu sayılması gerekiyor, bunu Bakanlıkla teyit etmek ilk iş. KOSGEB 2026/01 çağrısının son günü iki hafta sonra; imalatçı firmalara hemen duyurulmalı.')

# ---------- 20 fon-ab
add('fon-ab', f'''<p class="eyebrow">Finansman · AB fonları</p>
<h2 class="fade-in">AB fonları: MASKO küme olarak başvurabilir</h2>
<table class="t fade-in" style="--i:1;font-size:24px">
<tr><th style="width:400px">Program</th><th>Ne sağlar?</th><th style="width:320px">MASKO için yol</th></tr>
<tr><td><b>Tek Pazar Programı (SMP) KOBİ ayağı</b></td><td>Türkiye katılımcı; Türk kuruluşlu 15 KOBİ ayağı projesi kabul edildi (AB 2026 Türkiye raporu)</td><td>Küme ortaklığı</td></tr>
<tr><td><b>Euroclusters</b> (SMP)</td><td>Küme kuruluşları başvurur; KOBİ'lere kademeli hibe. Örnek: RENEW-BOOSTER 2. çağrı KOBİ başına 60.000 €'ya kadar, Türkiye uygun</td><td>Avrupa mobilya ve tasarım kümelerine ortak olmak</td></tr>
<tr><td><b>Dijital Avrupa Programı</b></td><td>2021–2027 bütçesi 7,5 Mr €; Türkiye ortaklık anlaşmasını 1 Eylül 2023'te imzaladı; Avrupa Dijital İnovasyon Merkezleri</td><td>Türkiye'deki EDIH'lerle firma hizmetleri</td></tr>
<tr><td><b>EBRD kaynağı · KOSGEB</b></td><td>KOBİ dijital dönüşümü için 300 M € kaynak</td><td>Firmaların dijital dönüşüm kredileri</td></tr>
<tr><td><b>Türkiye-AB İş Dünyası Diyaloğu II</b> (IPA III)</td><td>6 M € proje; oda ortaklıklarına proje başına 100–150 bin € hibe (son çağrı Şubat 2026'da sonuçlandı)</td><td>İTO ile AB'deki bir mobilya odası ortaklığı</td></tr>
</table>
<div class="card hi fade-in" style="--i:2;flex-direction:row;gap:40px;align-items:center"><span class="tag" style="white-space:nowrap">Hedef</span><p class="tx">3 yılda AB kaynaklarından en az 500 bin € (≈{M(ab)} M TL). Kabule bağlı; temel senaryoda sıfır alındı.</p></div>''', cls='alt',
 src='Kaynak: AB Komisyonu Türkiye 2026 Raporu; AB Türkiye Delegasyonu; ECDI; Grant-grants; KOSGEB; TOBB; ab.gov.tr.',
 notes='AB fonları doğrudan ve kesin değil; bu yüzden bütçede "temel" ve "fonlu" iki senaryo gösteriyoruz. IPA III rekabetçilik bileşeninde 2026 için MASKO\'ya uygun bir KOBİ çağrısı bulamadık; çıkarsa eklenir.')

# ---------- 21 finansman (100% bars)
cats=[('UR-GE (%75 hibe)',urge,PAL[0]),('Firma katkısı (%50)',firma,PAL[1]),('Üyelik gelirleri',uyelik,PAL[2]),('İSTKA ve AB fonları',None,PAL[3]),('MASKO öz kaynağı',None,PAL[4])]
sc1=[urge,firma,uyelik,0,masko]; sc2=[urge,firma,uyelik,istka+ab,masko2]
W=1664; bh=90
sv=[f'<svg aria-label="Finansman yapısı, iki senaryo" width="{W}" height="330" viewBox="0 0 {W} 330" xmlns="http://www.w3.org/2000/svg" style="font-family:Inter,Arial,sans-serif">']
for r,(lab,vals) in enumerate([('Temel senaryo',sc1),('Fonlu senaryo',sc2)]):
  y=40+r*160; x=0
  sv.append(f'<text x="0" y="{y-12}" font-size="26" font-weight="600" fill="{INK}">{lab}</text>')
  for i,v in enumerate(vals):
    if v<=0: continue
    w=W*v/T; c=cats[i][2]
    sv.append(f'<rect x="{x+1:.1f}" y="{y}" width="{w-2:.1f}" height="{bh}" rx="3" fill="{c}"/>')
    tc=INK if i==3 else '#FFFFFF'
    if w>150:
      sv.append(f'<text x="{x+16:.1f}" y="{y+38}" font-size="28" font-weight="700" fill="{tc}">%{round(v/T*100)}</text>')
      sv.append(f'<text x="{x+16:.1f}" y="{y+72}" font-size="24" fill="{tc}">{M(v)} M TL</text>')
    x+=w
sv.append('</svg>')
leg=''.join(f'<p><span class="sw" style="background:{c}"></span>{n}</p>' for n,_,c in cats)
add('finansman', f'''<p class="eyebrow">Finansman yapısı · 3 yıl, {M(T)} M TL</p>
<h2 class="fade-in">Fonlarla MASKO'nun payı %{round(masko/T*100)}'den %{round(masko2/T*100)}'e iner</h2>
<div class="fade-in" style="--i:1">{''.join(sv)}</div>
<div class="legend fade-in" style="--i:2">{leg}</div>
<div class="grid3 fade-in" style="--i:3">
<div class="kpi"><p class="num s">{M(urge)} M TL</p><p class="tx">UR-GE: {M(urge_a)} M TL eğitim, danışmanlık ve tanıtım + {M(urge_b)} M TL alım heyeti ve sanal B2B</p></div>
<div class="kpi"><p class="num s">{M(masko)} → {M(masko2)}</p><p class="tx">MASKO öz kaynağı, M TL (yıllık ortalama {M(masko2/3)} M TL)</p></div>
<div class="kpi"><p class="num s">{M(istka+ab)} M TL</p><p class="tx">fonlu senaryo: İSTKA 2027 çağrısı {M(istka)} + AB {M(ab)}</p></div>
</div>''',
 src=f'Varsayımlar: UR-GE uygun harcamanın %75\'i, limitlerle sınırlı; firma katkısı içerik paketlerinin %50\'si; üyelik 150/300/380 firma × 3.000/3.500/4.000 TL/ay; İSTKA 5–20 M TL aralığının ortası; AB 500 bin €.',
 notes='Temel senaryoda yalnızca kesine yakın kaynaklar var: UR-GE, firma katkısı ve üyelik. Fonlu senaryo İSTKA ve AB başvurularının kabulüne bağlı. Firmalar kendi katkılarını KOSGEB ve e-ihracat desteğiyle finanse edebilir; bu, MASKO bütçesinin dışında ek bir kaldıraç.')

# ---------- 22 hedefler
add('hedefler', '''<p class="eyebrow">Ölçütler ve hedefler</p>
<h2 class="fade-in">Başarıyı her yıl aynı taramayla, bağımsız ölçeceğiz</h2>
<table class="t fade-in" style="--i:1;font-size:28px">
<tr><th>Gösterge</th><th class="r">Bugün</th><th class="r">2027</th><th class="r">2028</th><th class="r">2029</th></tr>
<tr><td>Çalışan web sitesi</td><td class="r">%63</td><td class="r">%80</td><td class="r">%90</td><td class="r hl">%97</td></tr>
<tr><td>Analitik ölçüm (406 firma)</td><td class="r">%49</td><td class="r">%70</td><td class="r">%85</td><td class="r hl">%90</td></tr>
<tr><td>Reklam pikseli (406 firma)</td><td class="r">%16</td><td class="r">%40</td><td class="r">%60</td><td class="r hl">%70</td></tr>
<tr><td>Arapça içerik</td><td class="r">%12</td><td class="r">%30</td><td class="r">%50</td><td class="r hl">%60</td></tr>
<tr><td>3D / AR ürün sunan firma</td><td class="r">%10</td><td class="r">%15</td><td class="r">%35</td><td class="r hl">%50</td></tr>
<tr><td>Ofis ve proje firmalarında LinkedIn</td><td class="r">1 firma</td><td class="r">%50</td><td class="r">%90</td><td class="r hl">%100</td></tr>
<tr><td>Ürünlü MASKO profili</td><td class="r">%83</td><td class="r">%100</td><td class="r">%100</td><td class="r hl">%100</td></tr>
</table>''',
 src='Kaynak: "Bugün" sütunu 2 Aralık 2026 taraması. Hedefler orta senaryo; pilot sonrası güncellenebilir.',
 notes='Aynı tarama her yıl tekrar edilecek; ilerleme ajansın kendi raporuna değil, bağımsız ölçüme dayanacak.')

# ---------- 23 riskler
add('riskler', '''<p class="eyebrow">Riskler</p>
<h2 class="fade-in">Riskler ve önlemler</h2>
<table class="t fade-in" style="--i:1">
<tr><th style="width:520px">Risk</th><th>Önlem</th></tr>
<tr><td>Firmaların düşük katılımı</td><td>Gönüllü pilot, sonuçların açık paylaşımı, düşük üyelik ücreti, %50 katkılı paketler</td></tr>
<tr><td>UR-GE uygunluğu ya da onayı gecikir</td><td>Ocak 2027'de Bakanlıkla ön görüşme; pilot MASKO bütçesinden başlar, UR-GE sonraki harcamaları kapsar</td></tr>
<tr><td>AB ve İSTKA başvuruları reddedilir</td><td>Temel senaryo bu fonlar olmadan kuruldu; fonlu senaryo yalnızca üst sınır</td></tr>
<tr><td>Irak pazarına bağımlılık</td><td>İngiltere, ABD, Körfez ve AB için dil ve reklam önceliği</td></tr>
<tr><td>Kur ve enflasyon</td><td>Yıllık bütçe onayı; 2026 fiyatları her yıl güncellenir; %10 yedek</td></tr>
<tr><td>Veri ve KVKK</td><td>Açık rıza ve çerez onayı, veri sahipliği sözleşmesi, verinin MASKO'da kalması</td></tr>
</table>''', cls='alt',
 src='Not: UR-GE ve destek tutarları her yıl başında güncellenir.',
 notes='En büyük risk katılım; ikincisi UR-GE uygunluğu. İkisi de ilk 90 günde netleşir.')

# ---------- 24 karar
add('karar', f'''<p class="eyebrow">Kuruldan istenen kararlar</p>
<h2 class="fade-in" style="font-size:72px">Bugün dört karar istiyoruz</h2>
<div class="grid2 fade-in" style="--i:1">
<div class="card"><span class="tag">1 · Onay</span><p class="tx">MASKO Dijital Liman projesinin onayı; uygulama yüklenicisi olarak Kolomp Agency ile sözleşme görüşmesinin başlatılması</p></div>
<div class="card"><span class="tag">2 · Pilot bütçesi</span><p class="tx">9,05 M TL (≈ €{tr(9.05*1000/EUR,0)} bin) Ocak–Mart 2027 pilot bütçesi</p></div>
<div class="card"><span class="tag">3 · Fon başvuruları</span><p class="tx">UR-GE başvurusunun MASKO adına yapılması; İSTKA ve AB çağrıları için yetki</p></div>
<div class="card"><span class="tag">4 · Sorumluluk</span><p class="tx">Yönetim kurulundan proje sponsoru, stüdyo için alan tahsisi ve 30 pilot firma çağrısı</p></div>
</div>
<p class="lead fade-in" style="--i:2">Kararlar alınırsa ilk adım: Ocak 2027'nin ilk haftasında pilot firma çağrısı ve Ticaret Bakanlığı ile UR-GE ön görüşmesi.</p>''', cls='dark',
 src=f'Toplam yatırım {M(T)} M TL (3 yıl) · temel senaryoda MASKO öz kaynağı {M(masko)} M TL · fonlu senaryoda {M(masko2)} M TL.',
 notes='Kapanış ve sorular.')

idx=json.load(open(D+'/deck.json'))
idx['order']=slides
idx['sections']={'s1':{'description':'Açılış ve yönetici özeti','start':'cover'},'s2':{'description':'Neden: tarama ve pazar verisi','start':'tarama'},'s3':{'description':'Türkiye ve dünya karşılaştırması','start':'tr-bench'},'s4':{'description':'Ne, kim, nasıl, nerede','start':'ne'},'s5':{'description':'Ne zaman ve pilot','start':'ne-zaman'},'s6':{'description':'Bütçe ve finansman','start':'birim-maliyet'},'s7':{'description':'Hedefler, riskler ve kararlar','start':'hedefler'}}
idx['cover']='cover'
json.dump(idx,open(D+'/deck.json','w'),ensure_ascii=False)
print(len(slides),slides)
