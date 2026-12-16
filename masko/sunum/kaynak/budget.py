# MASKO Dijital Liman bütçe modeli (2026 fiyatları, milyon TL, KDV hariç)
EUR=55.3
L=[
 ("Proje yönetimi ve raporlama","altyapi",[3.0,3.0,3.0],"250 bin TL/ay"),
 ("Ortak portal (TR/EN/AR, katalog, teklif, B2B sipariş)","altyapi",[4.5,4.4,3.9],"MVP + modüller"),
 ("Ölçüm, veri ve KVKK altyapısı","altyapi",[2.75,2.75,2.7],"15 bin TL/firma + panel"),
 ("Firma vitrin siteleri","icerik",[9.0,9.0,4.8],"60 bin TL/firma; 150+150+80"),
 ("Ürün fotoğrafı","icerik",[9.0,9.0,4.8],"40 ürün × 1.500 TL/firma"),
 ("3D / AR ürün modeli","icerik",[2.4,16.0,12.0],"8.000 TL/ürün; 300+2.000+1.500"),
 ("Arapça ve İngilizce içerik","icerik",[3.75,3.75,2.0],"25 bin TL/firma"),
 ("MASKO ortak sosyal medya","pazarlama",[1.08,1.08,1.08],"90 bin TL/ay"),
 ("Yurt dışı dijital reklam (medya)","pazarlama",[6.0,9.0,12.0],"hedef pazarlar"),
 ("Alım heyeti, sanal B2B, Design Week","pazarlama",[0.0,7.0,12.0],"UR-GE programları"),
 ("İçerik ve canlı yayın stüdyosu","destek",[3.7,1.2,1.2],"kurulum + işletme"),
 ("Firma eğitimleri ve danışmanlık","destek",[1.5,1.5,1.5],"yılda 12 modül"),
]
yrs=[0,0,0]
grp={}
for n,g,v,_ in L:
  for i in range(3): yrs[i]+=v[i]; grp.setdefault(g,[0,0,0])[i]+=v[i]
res=[round(y*0.10,2) for y in yrs]
grp['destek']=[grp['destek'][i]+res[i] for i in range(3)]
tot=[round(yrs[i]+res[i],2) for i in range(3)]
T=sum(tot)
icerik=sum(sum(v) for n,g,v,_ in L if g=='icerik')
firma=icerik*0.5
uyelik=150*3000*9/1e6+300*3500*12/1e6+380*4000*12/1e6
elig=9.0+4.5+3.24+27.0
urge_a=min(elig*0.75,29.594373)
urge_b=19.0*0.75
urge=urge_a+urge_b
masko=T-urge-firma-uyelik
istka=15.0; ab=0.5*EUR
masko2=masko-istka-ab
if __name__=='__main__':
  print('yrs',yrs,'res',res,'tot',tot,'T',round(T,2),'EUR',round(T/EUR,2))
  print('grp',{k:[round(x,2) for x in v] for k,v in grp.items()})
  print('icerik',icerik,'firma',firma,'uyelik',uyelik,'urge',round(urge_a,2),round(urge_b,2),round(urge,2))
  print('masko',round(masko,2),'masko2',round(masko2,2),'ab',ab)
  for k,v in [('urge',urge),('firma',firma),('uyelik',uyelik),('masko',masko)]: print(k, round(v/T*100,1))
  print('fonlu', [round(x/T*100,1) for x in [urge,firma,uyelik,istka+ab,masko2]])
