import logging
import math
from datetime import datetime
from random import choice, uniform
from urllib.parse import quote_plus


logger = logging.getLogger(__name__)

_USER_STORE = []


def _db_add_user(payload):
    try:
        from database.crud import add_user
        return add_user(payload)
    except Exception as exc:
        logger.debug("DB add_user skipped: %s", exc)
        return None


def _db_update_user(email, fields):
    try:
        from database.crud import update_user_by_email
        return update_user_by_email(email, fields)
    except Exception as exc:
        logger.debug("DB update_user skipped: %s", exc)
        return False


def _hydrate_users_from_db():
    """Uygulama ilk import edildiğinde DB'deki kullanıcıları ve tamircileri
    bellekteki yapılarla senkronize eder. DB ulaşılamıyorsa sessizce geçilir."""
    try:
        from database.crud import init_db, list_users
    except Exception:
        return
    try:
        init_db()
        users = list_users()
    except Exception as exc:
        logger.debug("DB hydrate skipped: %s", exc)
        return
    for u in users:
        _USER_STORE.append(u)
        if u.get("user_type") == "mechanic" and u.get("mechanic_id"):
            if any(m["id"] == u["mechanic_id"] for m in _MECHANICS):
                continue
            _MECHANICS.append({
                "id": u["mechanic_id"],
                "name": u.get("company_name") or f"{u.get('first_name','')} {u.get('last_name','')}".strip(),
                "rating": 4.5,
                "reviews": 0,
                "specialty": u.get("specialty") or "Kaporta & Boya",
                "phone": u.get("company_phone") or u.get("phone") or "",
                "address": f"{u.get('company_address','')}, {u.get('district','')}/{u.get('city','')}",
                "lat": _USER_LOCATION["lat"],
                "lon": _USER_LOCATION["lon"],
                "color": "#4f6bff",
                "online": True,
                "experience_years": u.get("experience_years") or 1,
                "brands": u.get("brands") or ["Tümü"],
            })


def _is_valid_email(email):
    email = email.strip()
    if "@" not in email or " " in email:
        return False
    local, _, domain = email.partition("@")
    return bool(local) and "." in domain


def register_user(first_name, last_name, phone, email):
    first_name = (first_name or "").strip()
    last_name = (last_name or "").strip()
    phone = (phone or "").strip()
    email = (email or "").strip().lower()

    if not first_name or not last_name or not phone or not email:
        return False, "Lütfen tüm alanları doldurun."
    if not _is_valid_email(email):
        return False, "Geçerli bir Gmail adresi girin."
    if len(phone) < 7:
        return False, "Geçerli bir telefon numarası girin."
    for user in _USER_STORE:
        if user["email"] == email:
            return False, "Bu Gmail adresi zaten kayıtlı."

    record = {
        "first_name": first_name,
        "last_name": last_name,
        "phone": phone,
        "email": email,
        "user_type": "customer",
        "plate": "",
        "car_brand": "",
        "car_model": "",
        "year": "",
        "photo_path": "",
    }
    saved = _db_add_user(record)
    if saved is not None:
        record = saved
    _USER_STORE.append(record)
    return True, "Kayıt başarıyla oluşturuldu."


def register_mechanic(first_name, last_name, phone, email,
                      company_name, city, district, postal_code, company_address):
    first_name = (first_name or "").strip()
    last_name = (last_name or "").strip()
    phone = (phone or "").strip()
    email = (email or "").strip().lower()
    company_name = (company_name or "").strip()
    city = (city or "").strip()
    district = (district or "").strip()
    postal_code = (postal_code or "").strip()
    company_address = (company_address or "").strip()

    required = [first_name, last_name, phone, email, company_name,
                city, district, postal_code, company_address]
    if not all(required):
        return False, "Lütfen tüm alanları doldurun."
    if not _is_valid_email(email):
        return False, "Geçerli bir Gmail adresi girin."
    if len(phone) < 7:
        return False, "Geçerli bir telefon numarası girin."
    for user in _USER_STORE:
        if user["email"] == email:
            return False, "Bu Gmail adresi zaten kayıtlı."

    existing_ids = {m["id"] for m in _MECHANICS}
    n = len(_MECHANICS) + 1
    while f"mx{n}" in existing_ids:
        n += 1
    mechanic_id = f"mx{n}"

    _MECHANICS.append({
        "id": mechanic_id,
        "name": company_name,
        "rating": 4.5,
        "reviews": 0,
        "specialty": "Kaporta & Boya",
        "phone": phone,
        "address": f"{company_address}, {district}/{city}",
        "lat": _USER_LOCATION["lat"],
        "lon": _USER_LOCATION["lon"],
        "color": "#4f6bff",
        "online": True,
        "experience_years": 1,
        "brands": ["Tümü"],
    })

    record = {
        "first_name": first_name,
        "last_name": last_name,
        "phone": phone,
        "email": email,
        "user_type": "mechanic",
        "mechanic_id": mechanic_id,
        "company_name": company_name,
        "company_phone": phone,
        "city": city,
        "district": district,
        "postal_code": postal_code,
        "company_address": company_address,
        "plate": "",
        "car_brand": "",
        "car_model": "",
        "year": "",
        "photo_path": "",
    }
    saved = _db_add_user(record)
    if saved is not None:
        record = saved
    _USER_STORE.append(record)
    return True, "Tamirci kaydı başarıyla oluşturuldu."


def login_user(email, phone):
    email = (email or "").strip().lower()
    phone = (phone or "").strip()

    if not email or not phone:
        return None, "Gmail ve telefon numarasını girin."
    for user in _USER_STORE:
        if user["email"] == email and user["phone"] == phone:
            return user, "Giriş başarılı."
    return None, "Gmail veya telefon numarası hatalı."


def get_mock_analysis_result():
    sample_results = [
        {
            "damage_status": "Hasarlı",
            "damage_level": "Hafif Hasar",
            "estimated_cost": "12.500 TL",
            "damaged_parts": ["Ön tampon", "Sol far"],
            "confidence": 0.88,
            "note": "Ön bölümde yüzeysel hasar tespit edildi."
        },
        {
            "damage_status": "Hasarlı",
            "damage_level": "Orta Hasar",
            "estimated_cost": "28.750 TL",
            "damaged_parts": ["Kaput", "Ön tampon", "Sağ çamurluk"],
            "confidence": 0.92,
            "note": "Birden fazla parçada onarım veya değişim gerekebilir."
        },
        {
            "damage_status": "Hasarlı",
            "damage_level": "Ağır Hasar",
            "estimated_cost": "61.900 TL",
            "damaged_parts": ["Kaput", "Tampon", "Far grubu", "Sol çamurluk"],
            "confidence": 0.95,
            "note": "Hasar seviyesi yüksek, ekspertiz doğrulaması önerilir."
        },
        {
            "damage_status": "Hasarsız / Belirsiz",
            "damage_level": "Tespit Edilemedi",
            "estimated_cost": "0 TL",
            "damaged_parts": [],
            "confidence": 0.73,
            "note": "Belirgin hasar tespit edilemedi veya görsel yetersiz."
        }
    ]
    return choice(sample_results)


# Default user location (Istanbul center) used until real location is detected
_USER_LOCATION = {"city": "İstanbul", "district": "Beşiktaş", "lat": 41.0422, "lon": 29.0083}


_MECHANICS = [
    {"id": "m1", "name": "Akdeniz Oto Servis", "rating": 4.7, "reviews": 312,
     "specialty": "Kaporta & Boya", "phone": "+90 212 555 0101",
     "address": "Merkez Mah. Atatürk Cad. No:12, Beşiktaş",
     "lat": 41.0421, "lon": 29.0064, "color": "#4f6bff", "online": True,
     "experience_years": 18, "brands": ["BMW", "Mercedes-Benz", "Audi", "Volkswagen"]},
    {"id": "m2", "name": "UstaKaporta İstanbul", "rating": 4.5, "reviews": 189,
     "specialty": "Kaporta Düzeltme", "phone": "+90 212 555 0202",
     "address": "Sanayi Sitesi 3. Blok, Şişli",
     "lat": 41.0595, "lon": 28.9875, "color": "#8b5cf6", "online": True,
     "experience_years": 12, "brands": ["Volkswagen", "Ford", "Toyota", "Honda", "Renault"]},
    {"id": "m3", "name": "Hızlı Tamir Garage", "rating": 4.3, "reviews": 276,
     "specialty": "Mekanik & Elektrik", "phone": "+90 212 555 0303",
     "address": "Yenişehir Mah. 1456 Sok. No:8, Kadıköy",
     "lat": 40.9906, "lon": 29.0285, "color": "#f59e0b", "online": False,
     "experience_years": 22, "brands": ["Hyundai", "Kia", "Nissan", "Peugeot"]},
    {"id": "m4", "name": "Yıldız Oto Boya", "rating": 4.6, "reviews": 421,
     "specialty": "Oto Boya & Pasta Cila", "phone": "+90 212 555 0404",
     "address": "Yeni Sanayi 7. Sokak No:24, Maslak",
     "lat": 41.1106, "lon": 29.0210, "color": "#10b981", "online": True,
     "experience_years": 15, "brands": ["BMW", "Mercedes-Benz", "Audi", "Volvo", "Tesla"]},
    {"id": "m5", "name": "Pro Oto Tamir Merkezi", "rating": 4.8, "reviews": 534,
     "specialty": "Komple Hasar Onarım", "phone": "+90 212 555 0505",
     "address": "Merkez Sanayi Bölgesi 14. Cad. No:45, Bakırköy",
     "lat": 40.9780, "lon": 28.8730, "color": "#ef4444", "online": True,
     "experience_years": 25, "brands": ["Fiat", "Dacia", "Renault", "Opel", "Citroën"]},
    {"id": "m6", "name": "Teknik Servis Otomotiv", "rating": 4.4, "reviews": 142,
     "specialty": "Elektronik Diagnoz", "phone": "+90 212 555 0606",
     "address": "Eski Sanayi Cad. No:67, Ümraniye",
     "lat": 41.0212, "lon": 29.1208, "color": "#06b6d4", "online": True,
     "experience_years": 10, "brands": ["Škoda", "SEAT", "Volkswagen", "Audi"]},
]


_hydrate_users_from_db()


def _haversine_km(lat1, lon1, lat2, lon2):
    r = 6371.0
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def get_user_location():
    return dict(_USER_LOCATION)


def set_user_location(city, district, lat, lon):
    _USER_LOCATION.update({"city": city, "district": district, "lat": lat, "lon": lon})


def detect_user_location_ip():
    """Detect user location from IP. Returns dict or None on failure."""
    try:
        import requests
        resp = requests.get("http://ip-api.com/json/?fields=status,city,regionName,lat,lon,country",
                            timeout=6)
        data = resp.json()
        if data.get("status") == "success" and data.get("country") in ("Turkey", "Türkiye", "TR"):
            loc = {
                "city": data.get("city") or "İstanbul",
                "district": data.get("regionName") or "",
                "lat": float(data.get("lat", 41.0082)),
                "lon": float(data.get("lon", 28.9784)),
            }
            set_user_location(**loc)
            return loc
    except Exception:
        pass
    return None


def get_nearby_mechanics(limit=None):
    user = _USER_LOCATION
    result = []
    for m in _MECHANICS:
        dist = _haversine_km(user["lat"], user["lon"], m["lat"], m["lon"])
        item = dict(m)
        item["distance_km"] = round(dist, 1)
        item["distance"] = f"{item['distance_km']} km"
        result.append(item)
    result.sort(key=lambda x: x["distance_km"])
    if limit:
        result = result[:limit]
    return result


def get_mechanic_by_id(mechanic_id):
    for m in get_nearby_mechanics():
        if m["id"] == mechanic_id:
            return m
    return None


def update_mechanic_profile(mechanic_id, company_name, company_phone,
                            city, district, postal_code, company_address,
                            specialty="", experience_years=0, brands=None):
    """Update the mechanic's public-facing record in _MECHANICS and the matching
    user record in _USER_STORE. Returns (ok, message)."""
    company_name = (company_name or "").strip()
    company_phone = (company_phone or "").strip()
    city = (city or "").strip()
    district = (district or "").strip()
    postal_code = (postal_code or "").strip()
    company_address = (company_address or "").strip()
    specialty = (specialty or "").strip()
    try:
        experience_years = int(experience_years)
    except (TypeError, ValueError):
        experience_years = 0
    if experience_years < 0:
        experience_years = 0
    if brands is None:
        brands_list = []
    elif isinstance(brands, str):
        brands_list = [b.strip() for b in brands.split(",") if b.strip()]
    else:
        brands_list = [str(b).strip() for b in brands if str(b).strip()]

    if not company_name or not company_phone or not city or not district \
            or not postal_code or not company_address:
        return False, "Lütfen tüm alanları doldurun."
    if not specialty:
        return False, "Lütfen uzmanlık alanı girin."
    if not brands_list:
        return False, "Lütfen en az bir marka girin."

    target = None
    for m in _MECHANICS:
        if m["id"] == mechanic_id:
            target = m
            break
    if target is None:
        return False, "Tamirhane kaydı bulunamadı."

    target["name"] = company_name
    target["phone"] = company_phone
    target["address"] = f"{company_address}, {district}/{city}"
    target["specialty"] = specialty
    target["experience_years"] = experience_years
    target["brands"] = brands_list

    updated_email = None
    for user in _USER_STORE:
        if user.get("mechanic_id") == mechanic_id:
            user["company_name"] = company_name
            user["company_phone"] = company_phone
            user["city"] = city
            user["district"] = district
            user["postal_code"] = postal_code
            user["company_address"] = company_address
            user["specialty"] = specialty
            user["experience_years"] = experience_years
            user["brands"] = brands_list
            updated_email = user.get("email")
            break
    if updated_email:
        _db_update_user(updated_email, {
            "company_name": company_name,
            "company_phone": company_phone,
            "city": city,
            "district": district,
            "postal_code": postal_code,
            "company_address": company_address,
            "specialty": specialty,
            "experience_years": experience_years,
            "brands": brands_list,
        })
    return True, "Tamirhane bilgileri güncellendi."


def get_mock_repairers():
    return get_nearby_mechanics()


_CONVERSATIONS = {}
_MOCK_REPLIES = {
    "greeting": [
        "Merhaba, hoş geldiniz. Size nasıl yardımcı olabilirim?",
        "Merhaba! Aracınızla ilgili detayları iletebilirsiniz.",
    ],
    "report_received": [
        "Raporu aldım, inceliyorum. Bir dakika içinde dönüş yapacağım.",
        "Analiz raporunuzu gördüm. Hasarlı parçaları değerlendiriyorum.",
    ],
    "quote": [
        "Belirtilen parçalar için işçilik dahil tahmini fiyatım {price} TL civarında. Aracı getirdiğinizde kesin fiyat verebilirim.",
        "Bu hasarlar için {price} TL civarında bir maliyet çıkarıyorum. Orijinal mi yan sanayi mi tercih edersiniz?",
        "Toplam işçilik + parça için {price} TL diyebilirim. Randevu almak ister misiniz?",
    ],
    "negotiate": [
        "Peşin ödemede {price} TL'ye yapabilirim, ne dersiniz?",
        "Fiyatta biraz esneklik sağlayabilirim, {price} TL uygun olur mu?",
    ],
    "fallback": [
        "Anladım. Başka bir sorunuz var mı?",
        "Tamamdır, not ediyorum.",
        "Aracı servise getirdiğinizde detaylı bakabiliriz.",
    ],
}


def get_conversation(mechanic_id):
    return list(_CONVERSATIONS.get(mechanic_id, []))


def add_message(mechanic_id, sender, text, attachment=None):
    msg = {
        "sender": sender,
        "text": text,
        "attachment": attachment,
        "time": datetime.now().strftime("%H:%M"),
    }
    _CONVERSATIONS.setdefault(mechanic_id, []).append(msg)
    return msg


def get_mechanic_inbox(mechanic_id):
    """Return the full conversation thread for a mechanic (for the workshop
    panel). Currently one thread per mechanic in the mock model."""
    messages = list(_CONVERSATIONS.get(mechanic_id, []))
    reports = [m.get("attachment") for m in messages
               if m.get("sender") == "user" and m.get("attachment")]
    return {"messages": messages, "reports": reports}


def generate_mock_reply(mechanic_id, user_text, has_attachment, price_hint=None):
    """Heuristic mock reply based on user's message context."""
    from random import choice
    t = (user_text or "").lower()
    if has_attachment:
        key = "report_received"
    elif any(w in t for w in ["merhaba", "selam", "iyi günler", "kolay gelsin"]):
        key = "greeting"
    elif any(w in t for w in ["fiyat", "ücret", "tutar", "ne kadar", "kaç"]):
        key = "quote"
    elif any(w in t for w in ["indirim", "anlaşalım", "düşür", "pazarlık", "biraz"]):
        key = "negotiate"
    else:
        key = "fallback"
    template = choice(_MOCK_REPLIES[key])
    if "{price}" in template and price_hint:
        template = template.format(price=price_hint)
    elif "{price}" in template:
        template = template.format(price="—")
    return template


def get_mock_marketplace_items():
    return [
        {"part": "Ön Tampon", "price": "8.450 TL", "platform": "Trendyol"},
        {"part": "Sol Far", "price": "3.250 TL", "platform": "Hepsiburada"},
        {"part": "Kaput", "price": "11.900 TL", "platform": "n11"},
    ]


_UNAVAILABLE = None

# Base prices reflect Turkish aftermarket averages (economy/standard segment, 2024-2025).
# Per-platform variation: marketplaces slightly higher (retailer margin), specialized parts
# stores slightly lower (direct supplier). Brand multiplier (_brand_multiplier) scales these.
_PART_PRICE_TABLE = {
    "ön tampon": {
        "Trendyol":        6890,
        "Hepsiburada":     7150,
        "n11":             6590,
        "ParçaDolu":       6250,
        "OtomotivParcasi": 6380,
        "ParçaDoktoru":    6540,
    },
    "tampon": {
        "Trendyol":        6890,
        "Hepsiburada":     7150,
        "n11":             6590,
        "ParçaDolu":       6250,
        "OtomotivParcasi": 6380,
        "ParçaDoktoru":    6540,
    },
    "arka tampon": {
        "Trendyol":        6350,
        "Hepsiburada":     6590,
        "n11":             6100,
        "ParçaDolu":       5790,
        "OtomotivParcasi": 5890,
        "ParçaDoktoru":    6050,
    },
    "sol far": {
        "Trendyol":        3890,
        "Hepsiburada":     4050,
        "n11":             3750,
        "ParçaDolu":       3490,
        "OtomotivParcasi": 3590,
        "ParçaDoktoru":    3690,
    },
    "sağ far": {
        "Trendyol":        3890,
        "Hepsiburada":     4050,
        "n11":             3750,
        "ParçaDolu":       3490,
        "OtomotivParcasi": 3590,
        "ParçaDoktoru":    3690,
    },
    "far grubu": {
        "Trendyol":        7690,
        "Hepsiburada":     7950,
        "n11":             7390,
        "ParçaDolu":       6990,
        "OtomotivParcasi": 7190,
        "ParçaDoktoru":    7290,
    },
    "kaput": {
        "Trendyol":        10890,
        "Hepsiburada":     11250,
        "n11":             10490,
        "ParçaDolu":       9890,
        "OtomotivParcasi": _UNAVAILABLE,
        "ParçaDoktoru":    10190,
    },
    "sol çamurluk": {
        "Trendyol":        4690,
        "Hepsiburada":     4850,
        "n11":             4490,
        "ParçaDolu":       4190,
        "OtomotivParcasi": 4290,
        "ParçaDoktoru":    4390,
    },
    "sağ çamurluk": {
        "Trendyol":        4690,
        "Hepsiburada":     4850,
        "n11":             4490,
        "ParçaDolu":       4190,
        "OtomotivParcasi": 4290,
        "ParçaDoktoru":    4390,
    },
    "çamurluk": {
        "Trendyol":        4690,
        "Hepsiburada":     4850,
        "n11":             4490,
        "ParçaDolu":       4190,
        "OtomotivParcasi": 4290,
        "ParçaDoktoru":    4390,
    },
    "kapı": {
        "Trendyol":        8890,
        "Hepsiburada":     9190,
        "n11":             8590,
        "ParçaDolu":       8090,
        "OtomotivParcasi": _UNAVAILABLE,
        "ParçaDoktoru":    8390,
    },
    "ayna": {
        "Trendyol":        1590,
        "Hepsiburada":     1650,
        "n11":             1520,
        "ParçaDolu":       _UNAVAILABLE,
        "OtomotivParcasi": 1450,
        "ParçaDoktoru":    1480,
    },
}


_PLATFORM_URL_TEMPLATES = {
    "Trendyol":        "https://www.trendyol.com/sr?q={q}",
    "Hepsiburada":     "https://www.hepsiburada.com/ara?q={q}",
    "n11":             "https://www.n11.com/arama?q={q}",
    "ParçaDolu":       "https://parcadolu.com/index.php?route=product/search&search={q}",
    "OtomotivParcasi": "https://www.otomotivparcasi.com/arama?q={q}",
    "ParçaDoktoru":    "https://www.parcadoktoru.com/index.php?route=product/search&search={q}",
}


def build_marketplace_search_url(platform, brand, model, part):
    query_parts = [p for p in [brand, model, part] if p]
    query = quote_plus(" ".join(query_parts))
    template = _PLATFORM_URL_TEMPLATES.get(platform)
    if not template:
        return ""
    return template.format(q=query)


_BRAND_TIERS = {
    "luxury": {"multiplier": 2.1, "brands": {"Porsche", "BMW", "Mercedes-Benz", "Audi", "Volvo", "Tesla"}},
    "premium": {"multiplier": 1.4, "brands": {"Volkswagen", "Škoda", "Mazda", "Honda", "Toyota", "Nissan", "SEAT"}},
    "standard": {"multiplier": 1.0, "brands": {"Ford", "Hyundai", "Kia", "Peugeot", "Citroën", "Opel", "Renault"}},
    "economy": {"multiplier": 0.8, "brands": {"Fiat", "Dacia"}},
}


def _brand_multiplier(brand):
    if not brand:
        return 1.0, "standart"
    for tier_name, tier in _BRAND_TIERS.items():
        if brand in tier["brands"]:
            return tier["multiplier"], tier_name
    return 1.0, "standart"


def _format_tl(amount):
    return f"{int(round(amount)):,}".replace(",", ".") + " TL"


def get_marketplace_prices_for_parts(damaged_parts, brand=None, model=None):
    multiplier, _ = _brand_multiplier(brand)
    results = []
    for part in damaged_parts:
        key = part.strip().lower()
        platform_prices = _PART_PRICE_TABLE.get(key)
        if platform_prices is None:
            for platform in _PLATFORM_URL_TEMPLATES.keys():
                results.append({
                    "part": part,
                    "price": "Fiyat bilgisi yok",
                    "platform": platform,
                    "url": build_marketplace_search_url(platform, brand, model, part),
                })
            continue
        for platform, base_price in platform_prices.items():
            if base_price is None:
                continue
            results.append({
                "part": part,
                "price": _format_tl(base_price * multiplier),
                "platform": platform,
                "url": build_marketplace_search_url(platform, brand, model, part),
            })
    return results


def get_brand_tier_label(brand):
    _, tier = _brand_multiplier(brand)
    return tier


def get_mock_history():
    return [
        {"date": "2026-04-20", "result": "Orta Hasar", "cost": "28.750 TL"},
        {"date": "2026-04-18", "result": "Hafif Hasar", "cost": "12.500 TL"},
        {"date": "2026-04-15", "result": "Ağır Hasar", "cost": "61.900 TL"},
    ]