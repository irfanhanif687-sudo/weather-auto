# FINAL V13 POST - REAL PHOTO + PREMIUM DESIGN - Reel jaisa - Sab errors ek saath fix
import os, requests, io, sys, traceback
from datetime import datetime, timezone, timedelta
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

print("=== V13 POST START - BETTER DESIGN ===")

CITIES = [
    ("Karachi", "Pakistan", 24.86, 67.00, 5.0, 1),
    ("Delhi", "India", 28.61, 77.20, 5.5, 0),
    ("Dubai", "UAE", 25.20, 55.27, 4.0, 2),
    ("Riyadh", "Saudi Arabia", 24.71, 46.67, 3.0, 3),
    ("Doha", "Qatar", 25.28, 51.53, 3.0, 3),
    ("Muscat", "Oman", 23.58, 58.38, 4.0, 2),
    ("Kuwait City", "Kuwait", 29.37, 47.97, 3.0, 3),
    ("London", "UK", 51.50, -0.12, 0.0, 6),
    ("New York", "USA", 40.71, -74.00, -5.0, 11),
    ("Toronto", "Canada", 43.65, -79.38, -5.0, 11),
    ("Paris", "France", 48.85, 2.35, 1.0, 5),
    ("Berlin", "Germany", 52.52, 13.40, 1.0, 5),
    ("Istanbul", "Turkey", 41.00, 28.97, 3.0, 3),
    ("Sydney", "Australia", -33.86, 151.20, 11.0, 19),
    ("Kuala Lumpur", "Malaysia", 3.13, 101.68, 8.0, 22),
]

# SIRF AASMAN WALI PHOTOS - Reel wali hi photos, post bhi match karega
PHOTOS = {
    "Sunny": ["https://images.unsplash.com/photo-1470252649378-9c29740c9fa8?w=1080&q=80&auto=format&fit=crop", "https://images.unsplash.com/photo-1502139214982-d0ad755818d8?w=1080&q=80&auto=format&fit=crop"],
    "Partly Cloudy": ["https://images.unsplash.com/photo-1534088568595-a066f410bcda?w=1080&q=80&auto=format&fit=crop", "https://images.unsplash.com/photo-1501630834273-4b5604d2ee31?w=1080&q=80&auto=format&fit=crop"],
    "Cloudy": ["https://images.unsplash.com/photo-1534088568595-a066f410bcda?w=1080&q=80&auto=format&fit=crop", "https://images.unsplash.com/photo-1478860409698-8707f313ee8b?w=1080&q=80&auto=format&fit=crop"],
    "Rainy": ["https://images.unsplash.com/photo-1428592953211-077101b2021b?w=1080&q=80&auto=format&fit=crop", "https://images.unsplash.com/photo-1519692933481-e162a57d6721?w=1080&q=80&auto=format&fit=crop"],
    "Thunderstorm": ["https://images.unsplash.com/photo-1605727216801-e27ce1d0cc28?w=1080&q=80&auto=format&fit=crop", "https://images.unsplash.com/photo-1534088568595-a066f410bcda?w=1080&q=80&auto=format&fit=crop"],
    "Snowy": ["https://images.unsplash.com/photo-1416431168657-a6d8f5c4f4e2?w=1080&q=80&auto=format&fit=crop", "https://images.unsplash.com/photo-1517299321609-52687d1bc55a?w=1080&q=80&auto=format&fit=crop"],
    "Foggy": ["https://images.unsplash.com/photo-1483664852095-d6cc6870702d?w=1080&q=80&auto=format&fit=crop", "https://images.unsplash.com/photo-1478860409698-8707f313ee8b?w=1080&q=80&auto=format&fit=crop"],
}

# Weather ke hisaab se icon color - drawing nahi, sirf chota dot + text
WEATHER_COLOR = {
    "Sunny": (255, 170, 0),
    "Partly Cloudy": (255, 180, 0),
    "Cloudy": (100, 130, 160),
    "Rainy": (0, 130, 255),
    "Thunderstorm": (80, 60, 140),
    "Snowy": (0, 160, 220),
    "Foggy": (130, 140, 150),
}

def cond(code, rain):
    try:
        if code in [0,1]: return "Sunny"
        if code in [2]: return "Partly Cloudy"
        if code in [3]: return "Cloudy"
        if code in [45,48]: return "Foggy"
        if code in [51,53,55,61,63,65,80,81,82]: return "Rainy"
        if code in [71,73,75,77,85,86]: return "Snowy"
        if code in [95,96,99]: return "Thunderstorm"
        if rain is not None and rain > 50: return "Rainy"
        if rain is not None and rain > 20: return "Cloudy"
        return "Sunny"
    except: return "Sunny"

def tip_for(c, rain):
    if c == "Rainy": return "Take umbrella with you."
    if c == "Thunderstorm": return "Stay indoors, stay safe."
    if c == "Sunny": return "Stay hydrated, wear sunglasses."
    if c == "Snowy": return "Wear warm clothes."
    if c == "Foggy": return "Drive carefully, low visibility."
    if c == "Cloudy": return "Pleasant day, enjoy."
    return "Beautiful day, enjoy."

def font(s, b=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        try: return ImageFont.truetype(p, s)
        except: continue
    try: return ImageFont.truetype("DejaVuSans.ttf", s)
    except: return ImageFont.load_default()

def get_weather(lat, lon):
    for attempt in range(3):
        try:
            url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max,weathercode&forecast_days=7&timezone=auto"
            d = requests.get(url, timeout=25).json()['daily']
            out = []
            for i in range(7):
                try: rain = int(d['precipitation_probability_max'][i] or 0)
                except: rain = 0
                out.append((d['time'][i], int(round(d['temperature_2m_max'][i])), int(round(d['temperature_2m_min'][i])), rain, cond(d['weathercode'][i], rain)))
            print(f"WEATHER OK - {len(out)} din")
            return out
        except Exception as e:
            print(f"Weather try {attempt+1} fail: {e}"); time.sleep(2)
    return []

def dn_short(s):
    try: return datetime.strptime(s, "%Y-%m-%d").strftime("%a")
    except: return s
def df(s):
    try: return datetime.strptime(s, "%Y-%m-%d").strftime("%d %b")
    except: return s

def make_gradient(condition, W=1080, H=1080):
    if condition == "Sunny": top, bot = (30,60,120), (255,150,60)
    elif condition == "Rainy": top, bot = (15,30,70), (30,90,160)
    elif condition == "Snowy": top, bot = (150,190,240), (245,248,255)
    else: top, bot = (40,60,90), (120,150,180)
    img = Image.new('RGB', (W, H), top)
    dr0 = ImageDraw.Draw(img, 'RGBA')
    for y in range(H):
        t = y / H
        dr0.line([(0,y),(W,y)], fill=(int(top[0]+(bot[0]-top[0])*t), int(top[1]+(bot[1]-top[1])*t), int(top[2]+(bot[2]-top[2])*t)))
    return img

_photo_cache = {}
def bg_photo(condition):
    W, H = 1080, 1080
    if condition in _photo_cache:
        return _photo_cache[condition].copy()
    img = None
    for url in PHOTOS.get(condition, PHOTOS["Cloudy"]):
        try:
            r = requests.get(url, timeout=25, headers={"User-Agent": "Mozilla/5.0"})
            if r.status_code == 200 and len(r.content) > 10000:
                img = Image.open(io.BytesIO(r.content)).convert('RGB')
                print(f"POST PHOTO OK -> {condition} SIZE={len(r.content)}")
                break
        except Exception as e:
            print(f"POST PHOTO FAIL {condition}: {e}")
            continue
    if img is None:
        img = make_gradient(condition, W, H)
    else:
        try:
            w, h = img.size
            scale = max(W/w, H/h)
            img = img.resize((int(w*scale), int(h*scale)), Image.LANCZOS)
            img = img.filter(ImageFilter.GaussianBlur(radius=1.0))
            left = (img.size[0]-W)//2; top_y = (img.size[1]-H)//2
            img = img.crop((left, top_y, left+W, top_y+H))
            img = ImageEnhance.Color(img).enhance(1.12)
            img = ImageEnhance.Contrast(img).enhance(1.04)
        except Exception as e:
            print(f"Photo resize fail: {e}")
            img = make_gradient(condition, W, H)
        _photo_cache[condition] = img.copy()
    return img

def make_post(city, country, days, date_str):
    W, H = 1080, 1080
    today = days[0]
    t_date, t_mx, t_mn, t_rain, t_c = today
    # 1. Background = Asli aasman photo
    bg = bg_photo(t_c)
    # 2. Halka safed dhundhla shade - taake card saaf lage
    overlay = Image.new('RGBA', (W, H), (255,255,255,0))
    dr_o = ImageDraw.Draw(overlay)
    for y in range(H):
        # Upar halka, neeche thora gehra safed
        alpha = int(10 + (60 * (y / H)))
        dr_o.line([(0,y),(W,y)], fill=(255,255,255,alpha))
    bg = Image.alpha_composite(bg.convert('RGBA'), overlay).convert('RGB')
    dr = ImageDraw.Draw(bg, 'RGBA')

    # 3. TOP BAR - Safed, premium - peela tez nahi
    dr.rounded_rectangle([0,0,1080,92], radius=0, fill=(255,255,255,255))
    dr.text((40,28), "WORLD WEATHER  •  DAILY UPDATE", fill=(15,25,55), font=font(30, True))
    dr.text((820,30), date_str.upper(), fill=(0,110,255), font=font(26, True))
    dr.line([(0,92),(1080,92)], fill=(230,235,245), width=2)

    # 4. MAIN CARD - Bada safed card, soft shadow jaisa
    dr.rounded_rectangle([36,116,1044,560], radius=32, fill=(0,0,0,40))
    dr.rounded_rectangle([30,110,1038,554], radius=32, fill=(255,255,255,255))
    # Left - City
    dr.text((70,140), city.upper(), fill=(15,25,55), font=font(62, True))
    dr.text((70,210), f"{country}  •  {df(t_date)}  •  6 AM Local", fill=(110,120,135), font=font(28, False))
    # Right - Weather dot + naam
    col = WEATHER_COLOR.get(t_c, (0,130,255))
    dr.ellipse([850,145,890,185], fill=col)
    dr.text((700,195), t_c, fill=(15,25,55), font=font(34, True))
    # Bada Temp
    dr.text((70,260), f"{t_mx}°", fill=(15,25,55), font=font(170, True))
    dr.text((360,300), "C", fill=(110,120,135), font=font(60, True))
    dr.text((360,380), f"Min {t_mn}°  •  Max {t_mx}°", fill=(90,100,115), font=font(30, False))
    # Rain bar
    dr.rounded_rectangle([70,470,970,492], radius=11, fill=(235,240,248,255))
    fill_w = int(900 * max(0, min(100, t_rain)) / 100)
    if fill_w > 10:
        dr.rounded_rectangle([70,470,70+fill_w,492], radius=11, fill=(0,130,255,255))
    dr.text((70,505), f"Rain Chance  {t_rain}%", fill=(0,100,220), font=font(28, True))
    dr.text((650,505), f"Tip: {tip_for(t_c, t_rain)}", fill=(90,100,115), font=font(26, False))

    # 5. 7-DAY LIST - Saaf, ek line me ek din
    y0 = 580
    dr.rounded_rectangle([30,y0,1038,1010], radius=28, fill=(255,255,255,255))
    # Header
    dr.text((70,y0+18), "NEXT 7 DAYS", fill=(15,25,55), font=font(28, True))
    dr.text((820,y0+18), "RAIN", fill=(110,120,135), font=font(26, True))
    dr.line([(70,y0+60),(998,y0+60)], fill=(235,240,248), width=2)
    for i, (d_date, d_mx, d_mn, d_rain, d_c) in enumerate(days):
        y = y0 + 70 + i*52
        is_today = (i == 0)
        if is_today:
            dr.rounded_rectangle([50,y-6,1018,y+44], radius=14, fill=(255,200,0,255))
        # Day
        dr.text((70,y), f"{dn_short(d_date)}  {df(d_date)}", fill=(15,25,55), font=font(28, True))
        # Weather
        c2 = WEATHER_COLOR.get(d_c, (0,130,255))
        dr.ellipse([430,y+8,452,30], fill=c2)
        dr.text((465,y), d_c, fill=(60,70,85), font=font(28, False))
        # Temp
        dr.text((700,y), f"{d_mn} - {d_mx}° C", fill=(15,25,55), font=font(28, True))
        # Rain
        dr.text((880,y), f"Rain {d_rain}%", fill=(0,100,220) if d_rain>20 else (110,120,135), font=font(28, True))
        if i < 6:
            dr.line([(70,y+44),(998,y+44)], fill=(240,244,250), width=1)

    # 6. BOTTOM - Ek line, overlap nahi
    dr.rounded_rectangle([30,1025,1038,1065], radius=20, fill=(15,25,55,255))
    dr.text((70,1035), "Follow For Daily Weather   •   Comment Your City  >>", fill=(255,255,255), font=font(26, True))

    out = f"post_{city.replace(' ','_')}.jpg"
    bg.convert('RGB').save(out, quality=93)
    print(f"POST OK -> {out} SIZE={os.path.getsize(out)}")
    return out

def post_photo(page_id, token, photo_path, caption):
    try:
        if not page_id or not token:
            print("ERROR: PAGE_ID ya TOKEN khali - Secrets check karo"); return {}
        url = f"https://graph.facebook.com/v19.0/{page_id}/photos"
        with open(photo_path, 'rb') as f:
            r = requests.post(url, data={"caption": caption, "access_token": token}, files={"source": f}, timeout=60)
        print("POST PHOTO ->", r.text[:1000])
        j = r.json()
        if "id" in j: print(f"POST HO GAYA - ID={j['id']}")
        else: print(f"POST FAIL: {j}")
        return j
    except Exception as e:
        print(f"Post error: {e}"); traceback.print_exc(); return {}

def caption(city, country, days, date_str):
    t = days[0]
    lines = "\n".join([f"{dn_short(d)} {df(d)}: {mn} - {mx} C | {c} | Rain {rain}%" for d,mx,mn,rain,c in days])
    tip = tip_for(t[4], t[3])
    return f"{city} - {country} Weather | {date_str} + NEXT 7 DAYS | 6 AM Local Update\n\nToday: {t[1]}C Max / {t[2]}C Min - {t[4]}\nRain Chance: {t[3]}%\nTip: {tip}\n\n7-Day Forecast:\n{lines}\n\nGood Morning {city}! {tip} Comment your city >> Follow for daily weather!\n#Weather #{city.replace(' ','')} #WorldWeatherDailyUpdate #Mausam #WeatherToday #GoodMorning #WeatherForecast"

if __name__ == "__main__":
    try:
        pid = os.getenv("PAGE_ID"); tok = os.getenv("PAGE_ACCESS_TOKEN"); only = (os.getenv("COUNTRY", "") or "").strip()
        print(f"PAGE_ID={pid} COUNTRY={only} TOKEN_HAI={'YES' if tok else 'NO'}")
        if not pid or not tok:
            print("ERROR: Secrets me PAGE_ID / PAGE_ACCESS_TOKEN nahi hai"); sys.exit(1)
        now = datetime.now(timezone.utc); due = []
        for c in CITIES:
            if only:
                if c[0].lower()==only.lower() or c[1].lower()==only.lower(): due.append(c)
            elif c[0]=="Delhi" and now.hour==0 and 25<=now.minute<=45: due.append(c)
            elif not only and c[5]==now.hour: due.append(c)
        print(f"DUE: {[x[0] for x in due]} UTC {now.strftime('%H:%M')}")
        if not due:
            print("Abhi kisi ka 6 AM nahi - manual me COUNTRY likho"); sys.exit(0)
        for city, country, lat, lon, off, uh in due:
            ds = (now + timedelta(hours=off)).strftime("%d %b %Y")
            print(f"=== POST {city} ===")
            days = get_weather(lat, lon)
            if not days: print("Weather nahi mili, skip"); continue
            cap = caption(city, country, days, ds)
            try: p = make_post(city, country, days, ds)
            except Exception as e:
                print(f"POST BANANE ME ERROR: {e}"); traceback.print_exc(); continue
            post_photo(pid, tok, p, cap); time.sleep(5)
        print("POST DONE - SAB HO GAYA")
    except Exception as e:
        print(f"MAIN ERROR: {e}"); traceback.print_exc(); sys.exit(1)
