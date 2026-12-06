# V19 POST - FINAL - Pic Only - Font Fix Included - No Line Fix Needed
import os, requests, io, sys, traceback, time, random
from datetime import datetime, timezone, timedelta
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
print("=== V19 POST START ===")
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
PHOTOS = {
    "Sunny": ["https://images.unsplash.com/photo-1470252649378-9c29740c9fa8?w=1080&q=85&auto=format&fit=crop", "https://images.unsplash.com/photo-1502139214982-d0ad755818d8?w=1080&q=85&auto=format&fit=crop", "https://images.unsplash.com/photo-1507537297725-6d42b61f4c0e?w=1080&q=85&auto=format&fit=crop"],
    "Partly Cloudy": ["https://images.unsplash.com/photo-1534088568595-a066f410bcda?w=1080&q=85&auto=format&fit=crop", "https://images.unsplash.com/photo-1501630834273-4b5604d2ee31?w=1080&q=85&auto=format&fit=crop", "https://images.unsplash.com/photo-1504609813442-a8924e83f76e?w=1080&q=85&auto=format&fit=crop"],
    "Cloudy": ["https://images.unsplash.com/photo-1534088568595-a066f410bcda?w=1080&q=85&auto=format&fit=crop", "https://images.unsplash.com/photo-1478860409698-8707f313ee8b?w=1080&q=85&auto=format&fit=crop", "https://images.unsplash.com/photo-1501630834273-4b5604d2ee31?w=1080&q=85&auto=format&fit=crop"],
    "Rainy": ["https://images.unsplash.com/photo-1428592953211-077101b2021b?w=1080&q=85&auto=format&fit=crop", "https://images.unsplash.com/photo-1519692933481-e162a57d6721?w=1080&q=85&auto=format&fit=crop", "https://images.unsplash.com/photo-1428592953211-077101b2021b?w=1080&q=85&auto=format&fit=crop"],
    "Thunderstorm": ["https://images.unsplash.com/photo-1605727216801-e27ce1d0cc28?w=1080&q=85&auto=format&fit=crop", "https://images.unsplash.com/photo-1534088568595-a066f410bcda?w=1080&q=85&auto=format&fit=crop", "https://images.unsplash.com/photo-1428592953211-077101b2021b?w=1080&q=85&auto=format&fit=crop"],
    "Snowy": ["https://images.unsplash.com/photo-1416431168657-a6d8f5c4f4e2?w=1080&q=85&auto=format&fit=crop", "https://images.unsplash.com/photo-1517299321609-52687d1bc55a?w=1080&q=85&auto=format&fit=crop", "https://images.unsplash.com/photo-1483664852095-d6cc6870702d?w=1080&q=85&auto=format&fit=crop"],
    "Foggy": ["https://images.unsplash.com/photo-1483664852095-d6cc6870702d?w=1080&q=85&auto=format&fit=crop", "https://images.unsplash.com/photo-1478860409698-8707f313ee8b?w=1080&q=85&auto=format&fit=crop", "https://images.unsplash.com/photo-1534088568595-a066f410bcda?w=1080&q=85&auto=format&fit=crop"],
}
WEATHER_COLOR = {"Sunny": (255, 170, 0), "Partly Cloudy": (255, 180, 0), "Cloudy": (100, 130, 160), "Rainy": (0, 130, 255), "Thunderstorm": (80, 60, 140), "Snowy": (0, 160, 220), "Foggy": (130, 140, 150)}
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
    paths = []
    if b:
        paths = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]
    else:
        paths = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "DejaVuSans.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"]
    for p in paths:
        try: return ImageFont.truetype(p, s)
        except: continue
    try: return ImageFont.truetype("DejaVuSans.ttf", s)
    except: return ImageFont.load_default()
def get_weather(lat, lon, city_offset=0):
    for attempt in range(3):
        try:
            cache_buster = int(time.time()) + random.randint(1, 1000)
            url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max,weathercode&forecast_days=7&timezone=auto&_cb={cache_buster}"
            headers = {"Cache-Control": "no-cache, no-store", "Pragma": "no-cache", "User-Agent": "Mozilla/5.0"}
            fetch_time = datetime.now(timezone.utc) + timedelta(hours=city_offset)
            print(f"LATEST FETCH - Try {attempt+1} - Time={fetch_time.strftime('%d %b %Y %H:%M')} - City Time")
            d = requests.get(url, timeout=25, headers=headers).json()['daily']
            out = []
            for i in range(7):
                try: rain = int(d['precipitation_probability_max'][i] or 0)
                except: rain = 0
                out.append((d['time'][i], int(round(d['temperature_2m_max'][i])), int(round(d['temperature_2m_min'][i])), rain, cond(d['weathercode'][i], rain)))
            today_in_city = (datetime.now(timezone.utc) + timedelta(hours=city_offset)).strftime("%Y-%m-%d")
            api_first_day = out[0][0] if out else "NONE"
            print(f"DATE CHECK - Aaj={today_in_city} | API={api_first_day}")
            if api_first_day != today_in_city:
                print(f"WARNING: Purana data - Dobara try"); time.sleep(2); continue
            print(f"LATEST DATA CONFIRMED - {out[0][0]} Fresh Hai! Temp {out[0][1]}C - {out[0][4]}")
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
    if condition in _photo_cache: return _photo_cache[condition].copy()
    img = None
    for url in PHOTOS.get(condition, PHOTOS["Cloudy"]):
        try:
            r = requests.get(url, timeout=25, headers={"User-Agent": "Mozilla/5.0"})
            if r.status_code == 200 and len(r.content) > 10000:
                img = Image.open(io.BytesIO(r.content)).convert('RGB')
                print(f"POST PHOTO OK -> {condition} SIZE={len(r.content)}"); break
        except Exception as e:
            print(f"POST PHOTO FAIL {condition}: {e}"); continue
    if img is None: img = make_gradient(condition, W, H)
    else:
        try:
            w, h = img.size; scale = max(W/w, H/h)
            img = img.resize((int(w*scale), int(h*scale)), Image.LANCZOS)
            img = img.filter(ImageFilter.GaussianBlur(radius=0.6))
            left = (img.size[0]-W)//2; top_y = (img.size[1]-H)//2
            img = img.crop((left, top_y, left+W, top_y+H))
            img = ImageEnhance.Color(img).enhance(1.20); img = ImageEnhance.Contrast(img).enhance(1.08); img = ImageEnhance.Brightness(img).enhance(1.05)
        except Exception as e:
            print(f"Photo resize fail: {e}"); img = make_gradient(condition, W, H)
        _photo_cache[condition] = img.copy()
    return img
def make_post(city, country, days, date_str):
    W, H = 1080, 1080
    t_date, t_mx, t_mn, t_rain, t_c = days[0]
    bg = bg_photo(t_c)
    overlay = Image.new('RGBA', (W, H), (255,255,255,0))
    dr_o = ImageDraw.Draw(overlay)
    for y in range(H):
        alpha = int(8 + (45 * (y / H)))
        dr_o.line([(0,y),(W,y)], fill=(255,255,255,alpha))
    bg = Image.alpha_composite(bg.convert('RGBA'), overlay).convert('RGB')
    dr = ImageDraw.Draw(bg, 'RGBA')
    dr.rounded_rectangle([0,0,1080,88], radius=0, fill=(255,255,255,255))
    dr.text((40,26), "WORLD WEATHER  •  DAILY UPDATE", fill=(15,25,55), font=font(30, True))
    dr.text((820,28), date_str.upper(), fill=(0,110,255), font=font(26, True))
    dr.line([(0,88),(1080,88)], fill=(230,235,245), width=2)
    dr.rounded_rectangle([36,112,1044,556], radius=32, fill=(0,0,0,35))
    dr.rounded_rectangle([30,106,1038,550], radius=32, fill=(255,255,255,255))
    dr.text((70,136), city.upper(), fill=(15,25,55), font=font(64, True))
    dr.text((70,208), f"{country}  •  {df(t_date)}  •  6 AM Local", fill=(110,120,135), font=font(28, False))
    col = WEATHER_COLOR.get(t_c, (0,130,255))
    dr.ellipse([852,142,892,182], fill=col)
    dr.text((700,192), t_c, fill=(15,25,55), font=font(34, True))
    dr.text((70,252), f"{t_mx}°", fill=(15,25,55), font=font(190, True))
    dr.text((380,300), "C", fill=(110,120,135), font=font(64, True))
    dr.text((380,385), f"Min {t_mn}°  •  Max {t_mx}°", fill=(90,100,115), font=font(30, False))
    dr.rounded_rectangle([70,468,970,490], radius=11, fill=(235,240,248,255))
    fill_w = int(900 * max(0, min(100, t_rain)) / 100)
    if fill_w > 10: dr.rounded_rectangle([70,468,70+fill_w,490], radius=11, fill=(0,130,255,255))
    dr.text((70,502), f"Rain Chance  {t_rain}%", fill=(0,100,220), font=font(28, True))
    dr.text((640,502), f"Tip: {tip_for(t_c, t_rain)}", fill=(90,100,115), font=font(26, False))
    y0 = 576
    dr.rounded_rectangle([30,y0,1038,1012], radius=28, fill=(255,255,255,255))
    dr.text((70,y0+16), "NEXT 7 DAYS", fill=(15,25,55), font=font(28, True))
    dr.text((820,y0+16), "RAIN", fill=(110,120,135), font=font(26, True))
    dr.line([(70,y0+58),(998,y0+58)], fill=(235,240,248), width=2)
    for i, (d_date, d_mx, d_mn, d_rain, d_c) in enumerate(days):
        y = y0 + 68 + i*52
        if i == 0: dr.rounded_rectangle([50,y-6,1018,y+44], radius=14, fill=(255,200,0,255))
        dr.text((70,y), f"{dn_short(d_date)}  {df(d_date)}", fill=(15,25,55), font=font(28, True))
        c2 = WEATHER_COLOR.get(d_c, (0,130,255))
        dr.ellipse([430,y+8,452,30], fill=c2)
        dr.text((465,y), d_c, fill=(60,70,85), font=font(28, False))
        dr.text((700,y), f"{d_mn} - {d_mx}° C", fill=(15,25,55), font=font(28, True))
        dr.text((880,y), f"Rain {d_rain}%", fill=(0,100,220) if d_rain>20 else (110,120,135), font=font(28, True))
        if i < 6: dr.line([(70,y+44),(998,y+44)], fill=(240,244,250), width=1)
    dr.rounded_rectangle([30,1024,1038,1066], radius=20, fill=(15,25,55,255))
    dr.text((70,1034), "Follow For Daily Weather   •   Comment Your City  >>", fill=(255,255,255), font=font(26, True))
    out = f"post_{city.replace(' ','_')}.jpg"
    bg.convert('RGB').save(out, quality=95)
    print(f"POST OK -> {out} SIZE={os.path.getsize(out)}")
    return out
def post_photo(page_id, token, photo_path, caption):
    try:
        if not page_id or not token:
            print("ERROR: PAGE_ID ya TOKEN khali"); return {}
        if not os.path.exists(photo_path):
            print(f"ERROR: Photo file nahi mili {photo_path}"); return {}
        print(f"TRY POST PHOTO - File={photo_path} Size={os.path.getsize(photo_path)}")
        url = f"https://graph.facebook.com/v19.0/{page_id}/photos"
        with open(photo_path, 'rb') as f:
            r = requests.post(url, data={"caption": caption, "published": True, "access_token": token}, files={"source": f}, timeout=60)
        print("POST PHOTO TRY 1 ->", r.text[:1500])
        j = r.json()
        if "id" in j:
            print(f"POST HO GAYA - ID={j['id']}")
            return j
        print(f"TRY 2 - Feed fallback, Error was: {j}")
        with open(photo_path, 'rb') as f:
            r2 = requests.post(f"https://graph.facebook.com/v19.0/{page_id}/feed", data={"message": caption, "access_token": token}, files={"source": f}, timeout=60)
        print("POST PHOTO TRY 2 ->", r2.text[:1500])
        return r2.json()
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
            else:
                local = now + timedelta(hours=c[4])
                if local.hour == 6 and 0 <= local.minute < 30:
                    due.append(c)
        print(f"DUE: {[x[0] for x in due]} UTC {now.strftime('%H:%M')}")
        if not due:
            print("Abhi kisi ka 6 AM nahi - auto wait"); sys.exit(0)
        for city, country, lat, lon, off, uh in due:
            print(f"=== POST {city} ===")
            days = get_weather(lat, lon, off)
            if not days: print("Weather nahi mili, skip"); continue
            try: ds = datetime.strptime(days[0][0], "%Y-%m-%d").strftime("%d %b %Y")
            except: ds = (now + timedelta(hours=off)).strftime("%d %b %Y")
            cap = caption(city, country, days, ds)
            try: p = make_post(city, country, days, ds)
            except Exception as e:
                print(f"POST BANANE ME ERROR: {e}"); traceback.print_exc(); continue
            post_photo(pid, tok, p, cap); time.sleep(5)
        print("POST DONE - SAB HO GAYA")
    except Exception as e:
        print(f"MAIN ERROR: {e}"); traceback.print_exc(); sys.exit(1)
