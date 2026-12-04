# FINAL - PYARI SOFT DHUN + CLEAN PICTURE - SAB CHECK KIYA HUA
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

def tip_for(c, rain):
    if c == "Rainy": return "Take umbrella with you."
    if c == "Thunderstorm": return "Stay indoors, stay safe."
    if c == "Sunny": return "Stay hydrated, wear sunglasses."
    if c == "Snowy": return "Wear warm clothes."
    if c == "Foggy": return "Drive carefully, low visibility."
    if c == "Cloudy": return "Pleasant day, enjoy."
    return "Beautiful day, enjoy."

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
    try: return datetime.strptime(s, "%Y-%m-%d").strftime("%A")
    except: return s
def dn_short(s):
    try: return datetime.strptime(s, "%Y-%m-%d").strftime("%a")
    except: return s
def df(s):
    try: return datetime.strptime(s, "%Y-%m-%d").strftime("%d %b")
    except: return s

def bg_for_weather(condition):
    W, H = 1080, 1920
    if condition == "Sunny": top, bot = (255, 190, 80), (255, 140, 40)
    elif condition == "Partly Cloudy": top, bot = (120, 180, 255), (255, 200, 120)
    elif condition == "Cloudy": top, bot = (90, 120, 160), (60, 80, 120)
    elif condition == "Rainy": top, bot = (40, 80, 140), (20, 40, 90)
    elif condition == "Thunderstorm": top, bot = (50, 40, 90), (20, 15, 50)
    elif condition == "Snowy": top, bot = (180, 220, 255), (240, 248, 255)
    elif condition == "Foggy": top, bot = (160, 170, 180), (110, 120, 130)
    else: top, bot = (10, 35, 85), (4, 15, 40)
    img = Image.new('RGB', (W, H), top)
    dr = ImageDraw.Draw(img, 'RGBA')
    for y in range(H):
        r = int(top[0] + (bot[0]-top[0]) * y / H)
        g = int(top[1] + (bot[1]-top[1]) * y / H)
        b = int(top[2] + (bot[2]-top[2]) * y / H)
        dr.line([(0, y), (W, y)], fill=(r, g, b))
    if condition == "Sunny":
        for rr, alpha in [(220, 35), (180, 45), (140, 60)]:
            dr.ellipse([820-rr, 300-rr, 820+rr, 300+rr], fill=(255, 220, 100, alpha))
        dr.ellipse([820-110, 300-110, 820+110, 300+110], fill=(255, 235, 150, 220))
    elif condition in ["Partly Cloudy", "Cloudy"]:
        for cx, cy, s in [(300, 350, 170), (750, 300, 200), (520, 460, 150)]:
            dr.ellipse([cx-s, cy-55, cx+s, cy+55], fill=(255, 255, 255, 50))
            dr.ellipse([cx-s+35, cy-85, cx+s-35, cy+25], fill=(255, 255, 255, 45))
        if condition == "Partly Cloudy":
            dr.ellipse([820-90, 280-90, 820+90, 280+90], fill=(255, 220, 100, 140))
    elif condition == "Rainy":
        dr.ellipse([700, 260, 950, 360], fill=(255, 255, 255, 90))
        dr.ellipse([650, 320, 900, 420], fill=(255, 255, 255, 80))
        for _ in range(70):
            x = random.randint(0, W); y = random.randint(200, 1700)
            dr.line([(x, y), (x-15, y+45)], fill=(180, 210, 255, 90), width=4)
    elif condition == "Thunderstorm":
        dr.polygon([(520, 250), (650, 250), (580, 450), (680, 450), (480, 750), (560, 500), (470, 500)], fill=(255, 220, 60, 150))
        for _ in range(50):
            x = random.randint(0, W); y = random.randint(200, 1700)
            dr.line([(x, y), (x-12, y+40)], fill=(180, 200, 255, 80), width=3)
    elif condition == "Snowy":
        for _ in range(80):
            x = random.randint(0, W); y = random.randint(200, 1700); r = random.randint(6, 16)
            dr.ellipse([x-r, y-r, x+r, y+r], fill=(255, 255, 255, 120))
    elif condition == "Foggy":
        for y in [400, 600, 800, 1100]:
            dr.rectangle([0, y, W, y+70], fill=(255, 255, 255, 35))
    return img, dr

# ===== PYARI SOFT DHUN - CHECK KI HUI =====
def make_dhun(duration=25.0, fps=44100):
    n = int(duration * fps)
    sig = np.zeros(n)
    # C Major - sab se pyara, sukoon wala scale
    notes = [261.63, 329.63, 392.00, 440.00, 523.25, 392.00, 329.63, 261.63]
    # Lori jaisi dhun - upar ja ke wapas neeche
    pattern = [0, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 0, 1]
    note_len = int(2.0 * fps)  # 2 sec per note - slow, sukoon wali
    idx = 0; step = 0
    while idx + note_len < n:
        ni = pattern[step % len(pattern)]; freq = notes[ni]
        tt = np.linspace(0, 2.0, note_len)
        # Aahista shuru, aahista khatam - koi jhatka nahi
        env = np.sin(np.pi * tt / 2.0) ** 1.5
        # Piano jaisa - main sur + halki chamak + halka harmony
        note = np.sin(2*np.pi*freq*tt) * env * 0.055  # bohat soft
        note += np.sin(2*np.pi*freq*2*tt) * env * 0.012
        note += np.sin(2*np.pi*(freq*1.5)*tt) * env * 0.008
        sig[idx:idx+note_len] += note; idx += note_len; step += 1
    # Fade In / Out - shuru me achanak nahi aayegi
    fade = int(1.0 * fps)
    sig[:fade] *= np.linspace(0, 1, fade)
    sig[-fade:] *= np.linspace(1, 0, fade)
    return np.clip(sig * 0.85, -0.9, 0.9)

def make_voice(text, idx):
    try:
        from gtts import gTTS
        fn = f"voice_{idx}.mp3"
        tts = gTTS(text=text, lang='en', slow=False)
        tts.save(fn)
        print(f"VOICE BANI -> {text}")
        return fn
    except Exception as e:
        print("Voice error:", e)
        return None

def make_video(city, country, days, date_str):
    from moviepy.editor import ImageClip, concatenate_videoclips, AudioFileClip, concatenate_audioclips, CompositeAudioClip
    from moviepy.audio.AudioClip import AudioArrayClip
    frames = []; audio_clips = []
    for idx, (date, mx, mn, rain, c) in enumerate(days):
        img, dr = bg_for_weather(c)
        dr.rectangle([0,0,1080,170], fill=(255,200,0,255))
        dr.text((60,35), "WORLD WEATHER DAILY UPDATE", fill=(10,30,60), font=font(36, True))
        dr.text((60,90), "Today + Next 7 Days  |  6 AM Local", fill=(60,60,60), font=font(26, False))
        dr.rounded_rectangle([60,580,1020,1180], radius=36, fill=(0,0,0,35))
        dr.rounded_rectangle([50,570,1010,1170], radius=36, fill=(255,255,255,240))
        dr.text((120,620), city.upper(), fill=(10,30,60), font=font(72, True))
        dr.text((120,710), f"{country}  |  {dn_short(date)}  |  {df(date)}", fill=(80,80,80), font=font(32, False))
        dr.text((120,800), f"{mx} C", fill=(10,30,60), font=font(110, True))
        dr.text((500,800), f"{c}", fill=(10,30,60), font=font(42, True))
        dr.text((500,870), f"Min: {mn} C  |  Max: {mx} C", fill=(80,80,80), font=font(32, False))
        dr.rounded_rectangle([120,980,920,1010], radius=15, fill=(220,230,240,255))
        fill_w = int(800 * rain / 100)
        if fill_w > 10:
            dr.rounded_rectangle([120,980,120+fill_w,1010], radius=15, fill=(0,120,255,255))
        dr.text((120,1030), f"Rain Chance: {rain}%", fill=(0,90,200), font=font(32, True))
        for d in range(7):
            d_date, d_mx, d_mn, d_rain, d_c = days[d]
            x = 60 + d*140
            is_today = (d == idx)
            bgc = (255,200,0,255) if is_today else (255,255,255,180)
            dr.rounded_rectangle([x,1250,x+125,1420], radius=18, fill=bgc)
            dr.text((x+25,1270), dn_short(d_date), fill=(10,30,60), font=font(24, True))
            dr.text((x+25,1310), f"{d_mx}°", fill=(10,30,60), font=font(28, True))
            dr.text((x+25,1350), f"{d_mn}°", fill=(100,100,100), font=font(24, False))
        # Picture me sirf ye 2 lines - Sound wali line HATA DI
        txt_col = (20,40,80) if c=="Snowy" else (255,255,255)
        dr.text((60,1480), "Follow For Daily Weather", fill=txt_col, font=font(38, True))
        dr.text((60,1540), "Comment Your City >>", fill=(255,200,0) if c!="Snowy" else (200,120,0), font=font(38, True))
        fn = f"frame_{idx}.jpg"
        img.convert('RGB').save(fn, quality=92)
        frames.append(fn)
        if idx == 0:
            speak = f"{city} weather. Today, {dn(date)}, {c}. Maximum {mx} degrees, minimum {mn} degrees. Rain chance {rain} percent. {tip_for(c, rain)}"
        else:
            speak = f"{dn(date)}, {c}. Maximum {mx} degrees, minimum {mn} degrees. Rain {rain} percent."
        voice_file = make_voice(speak, idx)
        if voice_file and os.path.exists(voice_file):
            try:
                ac = AudioFileClip(voice_file)
                ac = ac.set_duration(min(max(ac.duration, 3.0), 4.5))
                audio_clips.append(ac)
            except Exception as e:
                print("Audio clip error:", e)
                snd = np.zeros((int(3.0*44100), 1)) * 0.01
                audio_clips.append(AudioArrayClip(snd, fps=44100))
        else:
            snd = np.zeros((int(3.0*44100), 1)) * 0.01
            audio_clips.append(AudioArrayClip(snd, fps=44100))
    clips = []
    for i, f in enumerate(frames):
        dur = audio_clips[i].duration if i < len(audio_clips) else 3.0
        clips.append(ImageClip(f).set_duration(dur))
    video = concatenate_videoclips(clips, method="compose")
    voice_audio = concatenate_audioclips(audio_clips)
    total_dur = voice_audio.duration
    dhun_sig = make_dhun(duration=total_dur, fps=44100)
    dhun_clip = AudioArrayClip(dhun_sig.reshape(-1, 1), fps=44100)
    dhun_clip = dhun_clip.volumex(0.25)  # aur halki - awaz ke neeche
    final_audio = CompositeAudioClip([voice_audio, dhun_clip.set_duration(total_dur)])
    video = video.set_audio(final_audio)
    out = f"reel_{city.replace(' ','_')}.mp4"
    video.write_videofile(out, fps=24, codec="libx264", audio_codec="aac", logger=None)
    print(f"VIDEO BANI -> {out} SIZE={os.path.getsize(out)} WITH VOICE + PYARI SOFT DHUN")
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
        vid = j1.get("video_id"); up = j1.get("upload_url")
        if not vid or not up:
            print("REEL START FAIL - PAGE_ID YA TOKEN GALAT HAI")
            return {}
        with open(video_path, 'rb') as f: data = f.read()
        print(f"UPLOAD KAR RAHE HAIN - SIZE={len(data)} VIDEO_ID={vid}")
        headers = {"Authorization": f"OAuth {token}", "file_size": str(len(data)), "offset": "0"}
        r2 = requests.post(up, data=data, headers=headers)
        print("REEL UPLOAD ->", r2.status_code, r2.text[:1000])
        if r2.status_code != 200 and r2.status_code != 201:
            print("UPLOAD FAIL"); return {}
        r3 = requests.post(url, data={"upload_phase": "finish", "video_id": vid, "description": caption, "video_state": "PUBLISHED", "access_token": token})
        print("REEL FINISH ->", r3.text[:1000])
        j3 = r3.json()
        if j3.get("success") == True:
            print("REEL HO GAYI - AB STATUS CHECK KAR RAHE HAIN")
            check_status(vid, token)
            return j3
        print("FINISH FAIL"); return j3
    except Exception as e:
        print("Reel error:", e); return {}

def caption(city, country, days, date_str):
    t = days[0]
    lines = "\n".join([f"{dn_short(d)} {df(d)}: {mn} - {mx} C | {c} | Rain {rain}%" for d,mx,mn,rain,c in days])
    tip = tip_for(t[4], t[3])
    return f"{city} - {country} Weather | {date_str} + NEXT 7 DAYS | 6 AM Local Update\n\nToday: {t[1]}C Max / {t[2]}C Min - {t[4]}\nRain Chance: {t[3]}%\nTip: {tip}\n\n7-Day Forecast:\n{lines}\n\nGood Morning {city}! {tip} Comment your city >> Follow for daily weather!\n#Weather #{city.replace(' ','')} #WorldWeatherDailyUpdate #Mausam #WeatherToday #GoodMorning #WeatherForecast"

if __name__ == "__main__":
    pid = os.getenv("PAGE_ID"); tok = os.getenv("PAGE_ACCESS_TOKEN"); only = os.getenv("COUNTRY", "").strip()
    now = datetime.now(timezone.utc); due = []
    for c in CITIES:
        if only:
            if c[0].lower()==only.lower() or c[1].lower()==only.lower(): due.append(c)
        elif c[0]=="Delhi" and now.hour==0 and 25<=now.minute<=45: due.append(c)
        elif not only and c[5]==now.hour: due.append(c)
    print(f"DUE: {[x[0] for x in due]} UTC {now.strftime('%H:%M')} COUNTRY_INPUT={only} PAGE_ID_USED={pid}")
    if not due:
        print("Abhi kisi ka 6 AM nahi hai"); exit(0)
    for city, country, lat, lon, off, uh in due:
        ds = (now + timedelta(hours=off)).strftime("%d %b %Y")
        print(f"=== REEL {city} ===")
        days = get_weather(lat, lon)
        if not days: print("Weather nahi mili, skip"); continue
        cap = caption(city, country, days, ds)
        try: v = make_video(city, country, days, ds)
        except Exception as e: print("VIDEO BANANE ME ERROR:", e); continue
        post_reel(pid, tok, v, cap); time.sleep(5)
    print("REEL DONE")
