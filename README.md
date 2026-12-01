# Altuntaş Pazarlama Paneli

Canlı panel: https://claude.ai/artifact/LdTfiDVV25PZNuUKBQDoXW

E-posta pazarlama (Mailchimp, Resend), sosyal medya (Metricool: Instagram, TikTok,
Pinterest, Google İşletme) ve web sitesi (Vercel: altuntaskilim.com.tr) tek sayfada.
Adaptör analizi için `ADAPTORLER.md` dosyasına bakın.

## Veri kaynakları

| Bölüm | Kaynak | Canlı mı |
|---|---|---|
| Sosyal medya | Metricool `getAnalyticsDataByMetrics` (marka 8202886) | Evet |
| İşlemsel e-posta | Resend `get-email-metrics` (haftalık) | Evet |
| Web sitesi | Vercel `list_deployments`, `get_runtime_errors` (web-global) | Evet |
| Mailchimp | Mailchimp API v3 okuması, 1 Aralık 2026 kopyası | Hayır |
| Adaptör analizi | Elle yazılmış değerlendirme | Hayır |
