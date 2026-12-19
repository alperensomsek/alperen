# ALgpt: İş İlanı Botu

ALgpt, Polonya'daki iş ilanı sitelerini her gün Word dosyandaki sırayla, **sayfa sayfa** tarar. Her ilanı CV'ne göre **çevrimdışı bir AI modeliyle** puanlar. Yalnızca **Varşova** ya da **Polonya'dan uzaktan** (remote/virtual) çalışılan ilanları değerlendirir. Uygun bulduğu **her** ilan için o ilana özel bir cover letter (`alperen-simsek-<pozisyon>-letter.pdf`) ve senin CV düzeninde, o ilanın ATS'sine göre uyarlanmış bir CV (`cv-alperen-<N>-simsek.pdf`) hazırlar ve ikisini ilanla birlikte tek Telegram mesajında gönderir.

```
scraper.py (gerçek Chrome, sayfalama)  →  analyzer.py (eleme)  →  matcher.py (AI puanı)
                                                                        ↓
                    Telegram  ←  notifier.py  ←  letters.py (cover letter) + cv_builder.py (ilana özel CV)
```

## Nasıl çalışır

**1. Tarama** ([scraper.py](scraper.py))
- 15 klasörü (turkish → operations → … → last 24 hours → companies) Word sırasıyla gezer. Süre dolarsa kaldığı link şifreli hafızaya yazılır ve ertesi gün oradan devam eder.
- **Sayfalama:** her aramada sonuç sayfalarını tek tek geçer. Yöntemler 14.11.2026'da canlı test edildi:

| Site | Yöntem | Test sonucu |
|---|---|---|
| TheProtocol | `pageNumber=` | 10 sayfa, 492 ilan |
| NoFluffJobs | `page=` | 6 sayfa, 100 ilan |
| Talent.com | `p=` | 6 sayfa |
| JobLeads, CareersInPoland, JustJoin, eFinancialCareers | `page=` | ✓ |
| Jooble | `p=` | ✓ (20.12.2026 eklendi) |
| Michael Page | `page=` (0'dan başlar) | ✓ |
| Pracuj.pl | `pn=` | ✓ |
| LinkedIn | herkese açık guest API, 10'ar ilan | 25 sayfaya kadar (250 ilan) |
| Glassdoor | "Load more" butonu | 30 → 60 |
| Amazon, Bulldogjob, HiringCafe | "Next" butonu | 50 / 200 / 184 |
| Indeed | yalnızca 1. sayfa | 2. sayfa giriş istiyor |
| RocketJobs | yalnızca ~50 ilan | sayfa yok |

- **Şirket kariyer sayfaları** ([company_sites.py](company_sites.py)): ~390 şirketin kendi kariyer sayfası (Google, Microsoft, Allegro, bankalar, Big4, FMCG, ilaç, lojistik…) `companies` klasöründe, en sonda taranır. 12.12.2026'da Polonya'da ofisi/merkezi olan 192 şirket eklendi. Her biri gerçek Chrome'la ya da ilan sisteminin API'siyle (Workday, SmartRecruiters, Greenhouse, Ashby) doğrulandı; ilansız tanıtım sayfaları eklenmedi. Liste uzadığı için şirket taraması bir günde bitmezse ertesi gün kaldığı yerden sürer.
  - Her site farklı bir altyapı kullandığı için (Workday, Oracle HCM, Phenom, SuccessFactors, Taleo, Eightfold, SmartRecruiters, Greenhouse, Lever, Ashby) site başına seçici yerine **genel ilan linki algılayıcısı** kullanılır. Gömülü iframe'ler de taranır.
  - **Konum kapısı:** bazı sitelerin URL'deki konum filtresi çalışmıyor. Kartında açıkça yurt dışı yazan ilanların detayı açılmaz. Detayda Polonya'ya (ya da Avrupa geneli uzaktan çalışmaya) dair kanıt yoksa ilan atlanır. Sağlık raporunda "yurtdışı" sütunu.
  - Linkler 12.12.2026'da gerçek Chrome'la tek tek açılıp doğrulandı. Ölü alan adları, 404'ler ve filtreyi yok sayan adresler düzeltildi (ör. Workday sitelerinde Polonya filtresinin parametre adı şirkete göre değişiyor: `locationCountry`, `Location_Country`, `Country`).
  - Şirket sitelerinde en fazla `COMPANY_MAX_PAGES` (3) sayfa gezilir. Yeni şirket eklemek için listeye bir `(ad, url)` satırı yeterli.
  - Bilinen bir sitenin seçicisi hiç ilan bulamazsa (site yapısı değişmişse) genel algılayıcı yedek olarak devreye girer.
- **Durma koşulları:** yeni ilan çıkmayınca, üst üste 2 sayfanın tamamı önceki günlerde görülmüşse ya da `MAX_PAGES` (10) dolunca durur. İlk çalışma derine iner, sonraki günler sadece yeni ilanlara kadar gider.
- Kaydırırken kartlar biriktirilerek toplanır. Kaydırdıkça eski kartları silen listelerde de ilan kaçmaz.
- **Engel aşma:** `patchright` + gerçek Google Chrome + görünür pencere (ekran dışında, sunucuda sanal ekranda).
  - Headless'ta engellenen Pracuj, Indeed, Glassdoor ve JobLeads bu kurulumla açıldı.
  - Tarayıcı profili kalıcıdır: çerez onayları ve Cloudflare izinleri hatırlanır.
  - Geçilemeyen detay sayfalarında ilan, arama kartı bilgisiyle yine değerlendirilir.

**2. Eleme** ([analyzer.py](analyzer.py), [location_filter.py](location_filter.py))
- **Şehir filtresi:** yalnızca Warsaw/Warszawa ya da uzaktan (remote, zdalnie, virtual, home office) çalışılan ilanlar geçer. Kraków, Gdańsk, Wrocław, Poznań… ofisli (hibrit ya da ofis) ilanlar elenir. "Warszawa, Kraków +2" gibi Varşova'yı içeren çok şehirli ilanlar geçer. "Remote - Germany" gibi yalnızca yurt dışından uzaktan ilanlar elenir.
  - Önce ilanın konum alanına ve arama kartına bakılır. Kart başka bir şehir gösteriyorsa detay sayfası hiç açılmaz (sağlık raporunda "şehir" sütunu).
  - Konum belirsizse açıklamadaki "Location: …" satırı ve "fully remote" gibi ifadeler okunur. Hiç kanıt yoksa ilan elenmez.
  - Kuyrukta bekleyen eski ilanlar da gönderimden önce yeniden kontrol edilir.
- Lehçe ya da İngilizce/Türkçe dışında yazılmış ilanlar elenir.
- Lehçe (B2+), Almanca vb. dil şartı olan ilanlar elenir.
- 5 yıldan fazla tecrübe isteyen (`MAX_YEARS_EXPERIENCE`), Senior/Manager/Lead, staj ve Java/.NET/SAP gibi teknolojiler içeren ilanlar elenir.

**3. Çevrimdışı AI puanı** ([matcher.py](matcher.py))
- Model `BAAI/bge-small-en-v1.5` (~67 MB, CPU). API, kota ve internet gerektirmez.
- Puan dört parçadan oluşur: anlamsal uyum, ilanın istediği becerilerden sende olanların oranı, başlıktaki rol ve kıdem/Türkçe/tecrübe yılı.
- Barajı (`MIN_MATCH_SCORE` = 70) geçen **bütün** ilanlar gönderilir; günlük sınır yok (`DAILY_SEND_LIMIT=0`).

**4. İlana özel cover letter** ([letters.py](letters.py))
- **Dosya adı:** `alperen-simsek-compliance-analyst-financial-crime-letter.pdf`. Her ilan ayrı klasörde üretilir, aynı isimli pozisyonlar çakışmaz.
- **ATS uyumu:** gerçek metin PDF, standart font, tek sütun, tek sayfa. Pozisyon ve şirket adı birebir geçer. PDF meta verisinde başlık, konu ve anahtar kelimeler bulunur.
- **Kendi ağzından:** mektup birinci şahısla yazılır ve senin imzanı taşır. Bot adı, puan, "match report" kutusu ve teknik terimler (Playwright, model adı) yoktur.
- **Sıralama:** ilk paragraf ilk elemeden geçiren bilgilerle başlar: anadil Türkçe (ilan Türkçe istiyorsa), C1 İngilizce, çalışma izni gerekmiyor, Amazon'da 2 yıl compliance.
- **Dürüst açık:** başlıktaki ana alan CV'nde yoksa (payroll, accounting, sales…) mektup bunu açıkça söyler ve aktarılabilir deneyimi gösterir. O alanla ilgili şartlar zayıf bir kanıtla eşleştirilmez. Bu ilanların puanı da 72 ile sınırlanır (Telegram'da "no direct payroll experience" yazar).
- **Şartınız → deneyimim:** model ilandan şart cümlelerini çıkarır ("is a plus" maddeleri hariç), CV'ne yeterince benzeyen 2-3 tanesini alıntılar ve altına birinci şahısla kanıtı yazar. Kanıt yoksa şart yazılmaz.
- **Beceri sayısı:** puan yerine sayılan şey yazılır: "I already work with six of the eight skills you list".
- **İnsan yazısı gibi** ([style_check.py](style_check.py), CV ile ortak): B2 düzeyinde sade İngilizce. Cümleler ilandan ilana değişir. Her üretimde AI dedektörlerinin baktığı şeyler kontrol edilir: kalıp kelimeler (delve, leverage, spearheaded, streamlined, utilize…), uzun tire, tekdüze cümle uzunluğu, art arda aynı kelimeyle başlayan cümleler. Sorun bulunursa konsola uyarı yazılır; testler 24 farklı kombinasyonu bununla denetler.
  - Not (12.12.2026): ZeroGPT, orijinal CV'yi ve elle yazılmış doğal mektup denemelerini de %100 "AI" saydı; 1776 tarihli bir metni %0. Bu tür siteler CV/mektup türünü işaretliyor, o yüzden bota bağlanmadı.
- İş arama aracın sona yakın tek cümleyle anılır.
- Her iddia [profile_data.py](profile_data.py)'den (CV) gelir (`EVIDENCE_FIRST`). Uydurma beceri ya da rakam yoktur. **Göndermeden önce her mektubu oku:** imza senin.

**5. İlana özel CV** ([cv_builder.py](cv_builder.py))
- **Düzen:** `cv-alperen-simsek.pdf` ile aynı (US Letter, Arial, ortalanmış başlıklar, sağa yaslı yer/tarih, başlıkta e-posta/LinkedIn/GitHub, altta GDPR onayı). Değişen yalnızca yazılardır.
- **Dosya adı:** `cv-alperen-1-simsek.pdf`, `cv-alperen-2-simsek.pdf`… Numara her gönderimde bir artar ve şifreli hafızada (`state.json.enc`) tutulur. Gönderim başarısız olursa numara geri alınır.
- **Ne değişir:**
  - Özet paragrafı: ilanın alanına (compliance/risk, veri, otomasyon, operasyon) göre her alan için 3 farklı açılıştan biri, 3 eğitim ve 3 beceri cümlesinden biri seçilir (aynı ilan hep aynı metni alır, farklı ilanlar farklısını). İlanın istediği ve CV'de gerçekten olan yöntemler (risk management, Root Cause Analysis, data validation, quality assurance…) öne çıkar. İlan Türkçe istiyorsa özet "Native Turkish…" ile **başlar**.
  - Maddeler: her Amazon maddesinin compliance/risk, veri ve süreç/kalite açısından yazılmış ayrı varyantları var; ilanın alanına uyan açı seçilir.
  - **İlan kopyalanmaz:** CV her zaman İngilizcedir (Türkçe isteyen ilanlarda da). İlan cümleleri alıntılanmaz, beceriler ilanın sırasıyla değil CV'nin sabit sırasıyla yazılır. Pozisyon ve şirket adı CV metninde geçmez, yalnızca PDF meta verisinde durur.
  - Maddeler: her madde için aynı bilgiyi farklı bir vurguyla anlatan 2-3 varyant var ([profile_data.py](profile_data.py) `CV_EXPERIENCE`). İlanın kelimeleriyle başlayan varyant seçilir. Maddelerin ve becerilerin sırası ilana göre değişir.
- **Ek bilgiler:** CV'de yazmayan ama onayladığın iki bilgi (ürünlerin EMEA/US mevzuatına göre incelenmesi, 20+ kişiye SOP ile mentorluk) yalnızca eşleştirmede ve cover letter'da kullanılır. İlana özel CV, CV'nin kendi içeriğine bağlı kalır.
- **Ne değişmez:** CV'de olmayan araç, rakam ya da ifade eklenmez. CV'deki hiçbir bilgi silinmez. `verify_cv` her üretimde bunu orijinal CV ile karşılaştırır (bütün rakamlar, kurumlar, tarihler, beceriler, ödüller yerinde mi; ilandaki Tableau/SAP gibi CV'de olmayan bir terim sızmış mı). Kontrol geçmezse ilana özel sürüm yerine orijinal metin gönderilir.
- **ATS:** gerçek metin PDF, tek sütun, tek sayfa, tablo ya da görsel yok. PDF meta verisinde pozisyon, şirket ve eşleşen beceriler bulunur. Üretimden sonra PDF bir ATS gibi okunup kontrol edilir.
- Mektup ve CV tek Telegram mesajında (belge albümü) gelir. Albüm gönderilemezse ikisi ayrı ayrı gönderilir.

## Online kurulum: GitHub Actions (public repo, ücretsiz ve sınırsız)

Public repolarda GitHub Actions dakikası **sınırsızdır** ve tek iş 6 saate kadar sürebilir. Daha önce yaşadığın "dakika bitti" sorunu private repo kotasından kaynaklanıyordu; Groq token sorunu da artık yok. Kişisel bilgiler koda yazılmaz:

1. Repo'yu GitHub'a **public** olarak push'la. `.env`, `state.json` ve `output/` `.gitignore`'da olduğu için gitmez. `state.json.enc` (şifreli hafıza) gider.
2. *Settings → Secrets and variables → Actions → New repository secret* ile şunları ekle:

   | Secret | Değer |
   |---|---|
   | `TELEGRAM_BOT_TOKEN` | @BotFather'dan aldığın token |
   | `TELEGRAM_CHAT_ID` | sohbet ID'n |
   | `STATE_KEY` | yereldeki `.env` dosyasındaki `STATE_KEY` değeri (**aynısı** olmalı, yoksa hafıza açılmaz) |
   | `CANDIDATE_EMAIL` / `CANDIDATE_PHONE` / `CANDIDATE_LINKEDIN` | mektup ve CV başlığındaki iletişim bilgileri |
   | `CANDIDATE_LOCATION` | CV başlığındaki adres, ör. `00-001, Warsaw, Poland` (varsayılan: Warsaw, Poland) |
   | `CANDIDATE_GITHUB` (isteğe bağlı) | varsayılan: github.com/alperenosmansimsek |

3. *Actions* sekmesinde **ALgpt Daily Jobs → Run workflow** ile ilk testi yap. Sonra her gün 05:17 UTC'de kendiliğinden çalışır.

Güvenceler:
- **Sessiz kalmaz:** iş hata verirse Telegram'a "⚠️ ALgpt hata verdi" mesajı ve log linki gelir.
- **Kapanmaz:** GitHub, 60 gün aktivite olmayan repolarda zamanlanmış işleri durdurur. Bot her gün hafızayı commit'lediği için repo hep aktif kalır.
- **Kontrol edilebilir:** her çalışmanın logunda site sağlık raporu var. GitHub sunucularının IP'si ev IP'sine göre Cloudflare'e daha sık takılabilir; ilk günlerde rapora bak.
- **İsim görünür:** public repoda kodla birlikte adın ve CV özetin (`profile_data.py`) görünür, LinkedIn profilin gibi. E-posta, telefon ve başvuru geçmişi görünmez.

### Alternatif: kendi sunucun (Oracle Cloud "Always Free")

Oracle Cloud'un ücretsiz katmanında süresiz bir Ubuntu sunucusu açılabilir (kayıtta kart doğrulaması ister). Repo'yu sunucuya klonla, `.env` dosyasını oluştur ve şunu çalıştır:

```bash
bash deploy/linux_vm_setup.sh     # Chrome + sanal ekran + Python ortamı + günlük cron
```

Kendi bilgisayarında çalıştırmak için de `install_task.ps1` hâlâ duruyor. Hangi yolu seçersen seç **yalnızca birini** kullan: hafızalar ayrı olduğu için ikisi birden çalışırsa aynı ilanlar iki kez gelir.

## Yerel kullanım

```bash
pip install -r requirements.txt
python main.py                       # tam çalışma
python main.py --dry-run             # Telegram'a gönderme, hafızayı kaydetme; PDF'ler output/letters/'a yazılır
python main.py --folders turkish --max-minutes 20
python main.py --sites pracuj.pl linkedin
python main.py --min-score 65 --limit 50
python main.py --no-cv               # yalnızca cover letter (CV'ler output/cvs/'a yazılır)
python -m pytest -q tests
```

## Ayarlar ([config.py](config.py))

| Ayar | Varsayılan | Etki |
|---|---|---|
| `MIN_MATCH_SCORE` | 70 | Gönderim barajı |
| `DAILY_SEND_LIMIT` | 0 (sınırsız) | Bir çalışmada en fazla kaç ilan |
| `MAX_PAGES` / `LINKEDIN_MAX_PAGES` | 10 / 25 | Arama başına en fazla sayfa |
| `STOP_AFTER_SEEN_PAGES` | 2 | Üst üste bu kadar sayfa tamamen görülmüşse dur |
| `RUN_TIME_BUDGET_MIN` | 120 (GitHub'da 240) | Tarama süresi |
| `BROWSER_WINDOW` | offscreen | İzlemek için `visible` |
| `WRITE_TAILORED_CV` | true | İlana özel CV üret ve gönder |

CV değişirse yalnızca [profile_data.py](profile_data.py)'yi güncelle (`CV_*` alanları CV'nin birebir metnidir; varyant eklerken orijinaldeki bütün rakam ve adları koru).

## Bilinen sınırlar

- Günlük ilan sayısı yeni ilan akışına bağlıdır. Testlerde detayı okunan ilanların ~%20'si uygun çıktı.
- Siteler tasarımını değiştirirse seçiciler bozulabilir. Sağlık raporunda birkaç gün "❌ ilan linki yok" görünen sitenin `CARD_SELECTORS`/`PAGINATION` ayarı güncellenmeli.
- Mektuplar ve CV'ler ilana göre uyarlanır, ama yapıları her ilanda aynıdır. **Göndermeden önce oku.**
- CV uyarlaması kural tabanlıdır (çevrimdışı, API yok): yeni cümle yazmaz, `profile_data.py`'deki onaylı varyantlar arasından seçer ve sıralar.
