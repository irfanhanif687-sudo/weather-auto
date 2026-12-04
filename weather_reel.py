# FINAL - ALL ERRORS FIX - PAGE_ID 1538502566002819
import os, requests, time, random
from datetime import datetime, timezone, timedelta
from PIL import Image, ImageDraw, ImageFont
import numpy as np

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

def cond(code, rain):
    if code in [0,1]: return "Sunny"
    if code in [2]: return "Partly Cloudy"
    if code in [3]: return "Cloudy"
    if code in [45,48]: return "Foggy"
    if code in [51,53,55,61,63,65,80,81,82]: return "Rainy"
    if code in [71,73,75,77,85,86]: return "Snowy"
    if code in [95,96,99]: return "Thunderstorm"
    if rain > 50: return "Rainy"
    if rain > 20: return "Cloudy"
    return "Sunny"

def font(s, b=True):
    try:
        p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
        return ImageFont.truetype(p, s)
    except:
        return ImageFont.load_default()

def get_weather(lat, lon):
    try:
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max,weathercode&forecast_days=7&timezone=auto"
        d = requests.get(url, timeout=20).json()['daily']
        out = []
        for i in range(7):
            rain = int(d['precipitation_probability_max'][i] or 0)
            out.append((d['time'][i], int(round(d['temperature_2m_max'][i])), int(round(d['temperature_2m_min'][i])), rain, cond(d['weathercode'][i], rain)))
        return out
    except Exception as e:
        print("Weather API error:", e)
        return []

def dn(s):
    try: return datetime.strptime(s, "%Y-%m-%d").strftime("%a")
    except: return s
def df(s):
    try: return datetime.strptime(s, "%Y-%m-%d").strftime("%d %b")
    except: return s

def bg(w, h, top, bot):
    img = Image.new('RGB', (w, h), top)
    dr = ImageDraw.Draw(img)
    for y in range(h):
        r = int(top[0] + (bot[0]-top[0]) * y / h)
        g = int(top[1] + (bot[1]-top[1]) * y / h)
        b = int(top[2] + (bot[2]-top[2]) * y / h)
        dr.line([(0, y), (w, y)], fill=(r, g, b))
    return img

def make_weather_sound(condition, duration=3.0, fps=44100):
    n = int(duration * fps)
    t = np.linspace(0, duration, n)
    wind = np.random.randn(n) * 0.05
    for i in range(1, n):
        wind[i] = wind[i]*0.1 + wind[i-1]*0.9
    if condition in ["Sunny", "Partly Cloudy"]:
        sig = wind * 0.5
        for _ in range(8):
            start = random.randint(0, n - 4000)
            freq = random.randint(2000, 3500)
            length = random.randint(1500, 3500)
            chirp_t = np.linspace(0, length/fps, length)
            chirp = np.sin(2*np.pi*freq*chirp_t) * np.exp(-chirp_t*8) * 0.25
            sig[start:start+length] += chirp
        return np.clip(sig, -0.9, 0.9)
    elif condition == "Rainy":
        rain = np.random.randn(n) * 0.35
        return np.clip(rain*0.6 + wind*0.3, -0.9, 0.9)
    elif condition == "Thunderstorm":
        rain = np.random.randn(n) * 0.3
        thunder = np.sin(2*np.pi*45*t) * np.exp(-t*1.2) * 0.6
        thunder += np.sin(2*np.pi*60*t) * np.exp(-((t-1.5)**2)*2) * 0.4
        return np.clip(rain*0.5 + thunder*0.6 + wind*0.2, -0.9, 0.9)
    else:
        return np.clip(wind*0.7, -0.9, 0.9)

def make_video(city, country, days, date_str):
    from moviepy.editor import ImageClip, concatenate_videoclips, AudioClip, concatenate_audioclips
    frames = []
    for idx, (date, mx, mn, rain, c) in enumerate(days):
        img = bg(1080, 1920, (10,35,85), (4,15,40))
        dr = ImageDraw.Draw(img)
        dr.rectangle([0,0,1080,190], fill=(255,200,0))
        dr.text((70,45), "WORLD WEATHER DAILY UPDATE", fill=(10,30,60), font=font(38, True))
        dr.text((70,105), "Today + Next 7 Days Forecast", fill=(60,60,60), font=font(28, False))
        dr.text((70,280), city.upper(), fill=(255,255,255), font=font(92, True))
        dr.text((70,400), country, fill=(255,200,0), font=font(52, True))
        dr.text((70,490), f"{dn(date)}  |  {df(date)}  |  Day {idx+1} / 7", fill=(255,255,255), font=font(38, True))
        dr.rounded_rectangle([70,620,1010,1250], radius=40, fill=(255,255,255))
        dr.text((140,880), f"{mx} C", fill=(10,30,60), font=font(130, True))
        dr.text((520,700), f"{c}", fill=(10,30,60), font=font(48, True))
        dr.text((520,790), f"Min: {mn} C", fill=(80,80,80), font=font(40, False))
        dr.text((520,860), f"Max: {mx} C", fill=(80,80,80), font=font(40, False))
        dr.text((520,930), f"Rain: {rain}%", fill=(0,120,255), font=font(40, True))
        sound_txt = "Birds" if c in ["Sunny","Partly Cloudy"] else "Rain" if c=="Rainy" else "Thunder" if c=="Thunderstorm" else "Wind"
        dr.text((70,1350), f"Sound: {sound_txt} - Sound On!", fill=(255,255,255), font=font(32, True))
        for d in range(7):
            x = 70 + d*95
            col = (255,200,0) if d==idx else (80,110,160)
            dr.ellipse([x,1430,x+55,1485], fill=col)
        dr.text((70,1560), "Follow For Daily Weather", fill=(255,255,255), font=font(42, True))
        dr.text((70,1620), "Comment Your City >>", fill=(255,200,0), font=font(42, True))
        dr.text((70,1780), f"World Weather Daily Update  |  {date_str}", fill=(180,210,255), font=font(28, False))
        fn = f"frame_{idx}.jpg"
        img.save(fn, quality=92)
        frames.append(fn)
    clips = [ImageClip(f).set_duration(3) for f in frames]
    video = concatenate_videoclips(clips, method="compose")
    audio_clips = []
    for (date, mx, mn, rain, c) in days:
        snd = make_weather_sound(c, duration=3.0)
        def make_func(s=snd, fps=44100):
            def f(tt):
                idx = np.clip((tt*fps).astype(int), 0, len(s)-1)
                return s[idx][:, None]
            return f
        audio_clips.append(AudioClip(make_func(), duration=3.0, fps=44100))
    full_audio = concatenate_audioclips(audio_clips)
    video = video.set_audio(full_audio)
    out = f"reel_{city.replace(' ','_')}.mp4"
    video.write_videofile(out, fps=24, codec="libx264", audio_codec="aac", logger=None)
    print(f"VIDEO BANI -> {out} SIZE={os.path.getsize(out)} WITH WEATHER SOUND")
    return out

def check_status(video_id, token):
    for i in range(10):
        time.sleep(30)
        try:
            r = requests.get(f"https://graph.facebook.com/v19.0/{video_id}?fields=status&access_token={token}")
            print(f"STATUS CHECK {i+1}/10 ->", r.text[:1000])
            j = r.json()
            st = j.get("status", {})
            pub = st.get("publishing_phase", {}).get("publish_status", "")
            code = st.get("video_status", "")
            if pub == "published":
                print("VIDEO PUBLISHED - AB REELS ME AAYEGI")
                return True
            if pub == "draft":
                print("VIDEO DRAFT ME HAI - PUBLISH NAHI HUI")
                return False
            if code in ["error", "failed"]:
                print("VIDEO FAIL HO GAYI")
                return False
        except Exception as e:
            print("Status check error:", e)
    print("STATUS CHECK KHATAM - 15 min baad Reels me dekho")
    return True

def post_reel(page_id, token, video_path, caption):
    try:
        url = f"https://graph.facebook.com/v19.0/{page_id}/video_reels"
        r1 = requests.post(url, data={"upload_phase": "start", "access_token": token})
        print("REEL START ->", r1.text[:1000])
        j1 = r1.json()
        vid = j1.get("video_id")
        up = j1.get("upload_url")
        if not vid or not up:
            print("REEL START FAIL - PAGE_ID YA TOKEN GALAT HAI")
            return {}
        with open(video_path, 'rb') as f:
            data = f.read()
        print(f"UPLOAD KAR RAHE HAIN - SIZE={len(data)} VIDEO_ID={vid}")
        headers = {"Authorization": f"OAuth {token}", "file_size": str(len(data)), "offset": "0"}
        r2 = requests.post(up, data=data, headers=headers)
        print("REEL UPLOAD ->", r2.status_code, r2.text[:1000])
        if r2.status_code != 200 and r2.status_code != 201:
            print("UPLOAD FAIL")
            return {}
        r3 = requests.post(url, data={"upload_phase": "finish", "video_id": vid, "description": caption, "video_state": "PUBLISHED", "access_token": token})
        print("REEL FINISH ->", r3.text[:1000])
        j3 = r3.json()
        if j3.get("success") == True:
            print("REEL HO GAYI - AB STATUS CHECK KAR RAHE HAIN")
            check_status(vid, token)
            return j3
        print("FINISH FAIL")
        return j3
    except Exception as e:
        print("Reel error:", e)
        return {}

def caption(city, country, days, date_str):
    t = days[0]
    lines = "\n".join([f"{dn(d)} {df(d)}: {mn} - {mx} C | {c} | Rain {rain}%" for d,mx,mn,rain,c in days])
    return f"{city} - {country} Weather | {date_str} + NEXT 7 DAYS | 6 AM Local Update\n\nToday: {t[1]}C Max / {t[2]}C Min - {t[4]}\nRain Chance: {t[3]}%\n\n7-Day Forecast:\n{lines}\n\nGood Morning {city}! Comment your city >> Follow for daily weather! Sound On! \n#Weather #{city.replace(' ','')} #WorldWeatherDailyUpdate #Mausam #WeatherToday #GoodMorning"

if __name__ == "__main__":
    pid = os.getenv("PAGE_ID")
    tok = os.getenv("PAGE_ACCESS_TOKEN")
    only = os.getenv("COUNTRY", "").strip()
    now = datetime.now(timezone.utc)
    due = []
    for c in CITIES:
        if only:
            if c[0].lower()==only.lower() or c[1].lower()==only.lower():
                due.append(c)
        elif c[0]=="Delhi" and now.hour==0 and 25<=now.minute<=45:
            due.append(c)
        elif not only and c[5]==now.hour:
            due.append(c)
    print(f"DUE: {[x[0] for x in due]} UTC {now.strftime('%H:%M')} COUNTRY_INPUT={only} PAGE_ID_USED={pid}")
    if not due:
        print("Abhi kisi ka 6 AM nahi hai")
        exit(0)
    for city, country, lat, lon, off, uh in due:
        ds = (now + timedelta(hours=off)).strftime("%d %b %Y")
        print(f"=== REEL {city} ===")
        days = get_weather(lat, lon)
        if not days:
            print("Weather nahi mili, skip")
            continue
        cap = caption(city, country, days, ds)
        try:
            v = make_video(city, country, days, ds)
        except Exception as e:
            print("VIDEO BANANE ME ERROR:", e)
            continue
        post_reel(pid, tok, v, cap)
        time.sleep(5)
    print("REEL DONE")
