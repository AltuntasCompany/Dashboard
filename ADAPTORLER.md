# Adaptör analizi (1 Aralık 2026)

Her bağlantı bu tarihte tek tek denendi.

## Pazarlamada kullanılanlar

### Metricool — sosyal medya (bağlı, canlı)
- Marka: **altuntashalikilim** (18 Kasım 2026'da bağlandı, saat dilimi Europe/Istanbul).
- Bağlı ağlar: Instagram, Pinterest, TikTok, Google İşletme Profili.
- Kasım verisi: Instagram 6 takipçi, 6 içerik, 141 görüntülenme; TikTok 6 video, henüz görüntülenme yok;
  Pinterest gösterim 0; Google İşletme Arama + Haritalar'da günde 1–7, toplam 78 görüntülenme.
- Eksikler: Facebook, YouTube, LinkedIn bağlı değil. Metricool web izleme kodu sitede yok
  (web trafiği 0). Aralık için planlanmış gönderi yok.

### Intuit Mailchimp — e-posta pazarlama (bağlı, panelde canlı değil)
- Hesap: 1 liste, **2.321 abone**, 0 abonelikten çıkma. Liste 26 Kasım'da kuruldu.
- 11 kampanya var, hiçbiri gönderilmedi: 5 Kara Cuma kampanyası "[CANCELLED]",
  5 Yılbaşı (HS26) kampanyası ve 1 adsız taslak bekliyor.
- MCP bağlantısında kampanya ve liste verisini ham okuyan araç yok (yalnızca planlama,
  düzenleme ve widget analitiği). Panel bu yüzden 1 Aralık kopyasını gösterir.
- Site bülten formu Mailchimp'e sunucu tarafında yazıyor (son kayıt 30 Kasım).

### Resend — işlemsel e-posta (bağlı, canlı)
- altuntaskilim.com.tr alan adı doğrulandı (eu-west-1), gönderim açık.
- Son hafta 7 e-posta gönderildi, 7'si teslim edildi. Hiç toplu gönderim (broadcast) yok.
- Açılma ve tıklama izleme **kapalı**; açılma oranı 0 görünür ama ölçülmüyor demektir.
- Öneri: işlemsel e-posta Resend'de, pazarlama e-postası Mailchimp'te kalsın.

### Vercel — web sitesi (bağlı, canlı)
- `web-global` → altuntaskilim.com.tr / www. Son 2 günde ~15 üretim yayını.
- `altuntas-galeri` projesinin özel alan adı yok.
- **Web Analytics kapalı**: ziyaretçi ve sayfa görüntüleme verisi alınamıyor.
- Son 7 günde 2 çalışma hatası: `/api/paytr-callback` "imza hatalı" (TEST ve X ekli,
  deneme bildirimine benziyor).

### Zoho CRM (bağlı)
- Bu panelde kullanılmadı. Bülten abonesi → aday → satış hunisi için eklenebilir.

## Bağlanamayanlar
Pazarlama eklentisindeki HubSpot, Klaviyo, Ahrefs, Similarweb, Supermetrics, Amplitude,
Canva, Figma, Notion ve Slack sunucuları ortamın ağ politikası tarafından engellendi.
HubSpot ve Klaviyo, Mailchimp + Zoho ile aynı işi yaptığı için gerekli değil. SEO verisi
isteniyorsa Ahrefs/Similarweb için ağ izni gerekir.

## Pazarlama dışı bağlı olanlar
Gmail, Google Drive, ClickUp, Cloudflare.

## Öncelikli yapılacaklar
1. Vercel'de web-global için Web Analytics'i açın.
2. Resend'de açılma/tıklama izlemeyi açın.
3. Yılbaşı (HS26) kampanyalarını zamanlayın; 2.321 aboneye henüz hiç gönderim yapılmadı.
4. Metricool'a Facebook'u bağlayın ve Aralık gönderilerini planlayın.
5. PayTR callback imza hatasını gerçek siparişte tekrar ediyor mu diye izleyin.
