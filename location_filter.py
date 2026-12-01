"""Şehir filtresi: yalnızca Varşova (Warsaw/Warszawa) ya da Polonya'dan uzaktan (remote/virtual) çalışılan işler.

Alperen başka bir şehre taşınamıyor: Kraków, Gdańsk, Wrocław... ofisli (hibrit/ofis) ilanlar elenir.
Kural sırası:
  1. Konum alanlarında (JSON-LD konumu, şehir, arama kartı) Varşova geçiyorsa → uygun
     ("Warszawa, Kraków +2" gibi çok şehirli ilanlar da uygun).
  2. Konum alanlarında remote / zdalnie / virtual / home office geçiyorsa → uygun
     (ama yalnızca yurt dışı bir ülke için uzaktansa, ör. "Remote - Germany", ret).
  3. Konum alanları başka bir Polonya şehri ya da yurt dışı söylüyorsa → ret.
  4. Konum alanları belirsizse ("Poland" ya da boş) açıklamaya bakılır: "Location: Kraków" gibi açık bir
     konum satırı, tam uzaktan ifadesi ("fully remote", "praca zdalna") ve geçen şehirler değerlendirilir.
     Hiç kanıt yoksa ilan elenmez (arama linklerinin çoğu zaten Varşova filtreli).
"""
from __future__ import annotations

import re

WARSAW_RE = re.compile(r"\b(warsaw|warszaw\w*|varsovi[ae]|warschau)\b", re.I)
# Konum alanında (kısa metin) uzaktan çalışma sinyali.
REMOTE_RE = re.compile(r"\b(remote\w*|zdaln\w*|virtual\w*|wirtualn\w*|home[- ]?office|work from home|wfh|"
                       r"telecommut\w*|anywhere|praca zdalna)\b", re.I)
# Açıklamada (uzun metin) "remote team" gibi gevşek kullanımlar sayılmaz: yalnızca açık ifadeler.
STRONG_REMOTE_RE = re.compile(
    r"\b(fully|100\s*%|full[- ]time|completely|entirely|permanently)\s*[- ]?remote\w*|\bremote[- ](first|only|"
    r"position|role|job|work(ing)?\s+(from|in)\s+(anywhere|poland|home))\b|\bwork(ing)? (fully )?remotely from "
    r"(anywhere|home|poland)\b|\bpraca (w pełni |całkowicie )?zdaln\w*|\b100\s*%\s*zdaln\w*|\bvirtual (role|position)\b"
    r"|\blocation\s*[:\-]\s*(remote|virtual)\b",
    re.I)
OTHER_PL_CITY_RE = re.compile(
    r"\b(krak[oó]w\w*|cracow|wroc[lł]aw\w*|gda[nń]sk\w*|gdyni\w*|sopot|tr[oó]jmiast\w*|tricity|pozna[nń]\w*|"
    r"[lł][oó]d[zź]|katowic\w*|lublin\w*|szczecin\w*|bydgoszcz\w*|bia[lł]ystok\w*|rzesz[oó]w\w*|toru[nń]\w*|"
    r"opol\w*|kielc\w*|olsztyn\w*|gliwic\w*|cz[eę]stochow\w*|radom\w*|zielona g[oó]ra|bielsko[- ]bia[lł]\w*|"
    r"sosnowiec\w*|tychy|rybnik\w*|elbl[aą]g\w*|p[lł]ock\w*|wa[lł]brzych\w*|tarn[oó]w\w*|legnic\w*|"
    r"koszalin\w*|kalisz\w*|gorz[oó]w\w*|zabrze|bytom\w*|chorz[oó]w\w*|ruda [sś]l[aą]ska|mys[lł]owic\w*|"
    r"stryk[oó]w)\b", re.I)  # Varşova banliyöleri (Piaseczno, Pruszków...) bilerek yok: taşınma gerektirmez
POLAND_RE = re.compile(r"\b(poland|polska|polen|pologne|polonia)\b|\bPL\b")
EUROPE_RE = re.compile(r"\b(emea|europe|eu|european union|cet|cest)\b", re.I)
FOREIGN_RE = re.compile(
    r"\b(united states|usa|india|bangalore|bengaluru|hyderabad|pune|chennai|mumbai|gurgaon|noida|united kingdom|"
    r"london|manchester|edinburgh|germany|deutschland|berlin|munich|frankfurt|hamburg|france|paris|spain|madrid|"
    r"barcelona|portugal|lisbon|ireland|dublin|netherlands|amsterdam|czech\w*|prague|brno|romania|bucharest|cluj|"
    r"hungary|budapest|singapore|china|shanghai|beijing|japan|tokyo|canada|toronto|mexico|brazil|philippines|manila|"
    r"new york|san francisco|seattle|austin|chicago|boston|sweden|stockholm|switzerland|zurich|geneva|italy|milan|"
    r"belgium|brussels|austria|vienna|denmark|copenhagen|finland|helsinki|norway|oslo|turkey|t[uü]rkiye|istanbul|"
    r"israel|tel aviv|dubai|egypt|cairo|south africa|australia|sydney|malaysia|kuala lumpur|vietnam|costa rica|"
    r"colombia|argentina|ukraine|kyiv|lithuania|vilnius|estonia|tallinn|latvia|riga|slovakia|bratislava|greece|"
    r"athens|bulgaria|sofia|serbia|belgrade|croatia|zagreb)\b", re.I)
# Açıklamada açık konum satırı: "Location: Kraków", "Lokalizacja: Gdańsk", "based in our Wrocław office".
LOCATION_LINE_RE = re.compile(
    r"(?:\blocations?|\blokalizacj\w*|miejsce pracy|place of work|work location|job location|based in|"
    r"office in|office location|workplace|where you.ll work)\s*[:\-–]?\s*([^\n]{0,80})", re.I)
# Scraper'ın konum bulunamadığında koyduğu eski yer tutucu: kanıt sayılmaz.
PLACEHOLDERS = {"warsaw / remote", "unknown", "see link", ""}

ALLOWED_TEXT = "Warsaw / Warszawa or remote (Poland)"


def _first(pattern: re.Pattern, text: str) -> str:
    m = pattern.search(text)
    return m.group(0) if m else ""


def _judge(text: str, foreign_check: bool = True) -> tuple[str, str]:
    """Kısa konum metni için karar: ("ok"|"reject"|"unknown", sebep).

    foreign_check=False: arama kartı gibi başlık/şirket de içeren metinlerde yurt dışı adı ("Turkish market,
    Turkey") konum sayılmaz; yalnızca Varşova / remote / başka Polonya şehri değerlendirilir.
    """
    if not text.strip():
        return "unknown", ""
    if WARSAW_RE.search(text):
        return "ok", "Warsaw"
    if REMOTE_RE.search(text):
        foreign = _first(FOREIGN_RE, text) if foreign_check else ""
        if foreign and not (POLAND_RE.search(text) or EUROPE_RE.search(text)):
            return "reject", f"remote only from {foreign}"
        return "ok", "remote"
    city = _first(OTHER_PL_CITY_RE, text)
    if city:
        return "reject", city
    foreign = _first(FOREIGN_RE, text) if foreign_check else ""
    if foreign and not POLAND_RE.search(text):
        return "reject", foreign
    return "unknown", ""


def location_reject(job: dict, card: str | None = None) -> str:
    """Ret sebebi döner ("City: Kraków (only Warsaw or remote)"); uygunsa ya da bilinmiyorsa boş string."""
    city = (job.get("city") or "").strip()
    loc = "\n".join(f for f in [job.get("location") or "", "" if city.lower() in PLACEHOLDERS else city] if f)
    card = card if card is not None else (job.get("card") or "")
    verdict, why = _judge(loc)
    if verdict == "unknown":  # kartta başlık/şirket de var: yurt dışı adları konum sayılmaz
        verdict, why = _judge(card, foreign_check=False)
    if verdict == "ok":
        return ""
    if verdict == "reject":
        return f"City: {why} (only {ALLOWED_TEXT})"

    # Konum alanları belirsiz: açıklamaya bak.
    desc = (job.get("description") or "")[:6000]
    title = job.get("title") or ""
    if REMOTE_RE.search(title) or STRONG_REMOTE_RE.search(desc):
        return ""
    for m in LOCATION_LINE_RE.finditer(desc):
        verdict, why = _judge(m.group(1), foreign_check=False)
        if verdict == "ok":
            return ""
        if verdict == "reject":
            return f"City: {why} (only {ALLOWED_TEXT})"
    if WARSAW_RE.search(desc):
        return ""
    city = _first(OTHER_PL_CITY_RE, f"{title}\n{desc}")
    if city:
        return f"City: {city} (only {ALLOWED_TEXT})"
    return ""


def card_wrong_city(card: str) -> str:
    """Arama kartı tek başına başka bir şehri gösteriyorsa (detay açılmadan elemek için) sebep döner."""
    verdict, why = _judge(card or "", foreign_check=False)
    return why if verdict == "reject" else ""
