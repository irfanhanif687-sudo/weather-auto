# FINAL - CHECK KIYA HUA - DHUN + WEATHER PICTURES + VOICE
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
        for rr, alpha in [(280, 40), (230, 50), (180, 70)]:
            dr.ellipse([W-380-rr, 280-rr, W-380+rr, 280+rr], fill=(255, 220, 100, alpha))
        dr.ellipse([W-380-120, 280-120, W-380+120, 280+120], fill=(255, 230, 130, 180))
    elif condition in ["Partly Cloudy", "Cloudy"]:
        for cx, cy, s in [(250, 350, 180), (750, 300, 220), (500, 500, 160)]:
            dr.ellipse([cx-s, cy-60, cx+s, cy+60], fill=(255, 255, 255, 45))
            dr.ellipse([cx-s+40, cy-90, cx+s-40, cy+30], fill=(255, 255, 255, 40))
        if condition == "Partly Cloudy":
            dr.ellipse([W-350-90, 280-90, W-350+90, 280+90], fill=(255, 220, 100, 120))
    elif condition == "Rainy":
        for _ in range(90):
            x = random.randint(0, W); y = random.randint(200, 1700)
            dr.line([(x, y), (x-15, y+45)], fill=(180, 210, 255, 90), width=4)
    elif condition == "Thunderstorm":
        dr.polygon([(520, 250), (650, 250), (580, 450), (680, 450), (480, 750), (560, 500), (470, 500)], fill=(255, 220, 60, 140))
        for _ in range(60):
            x = random.randint(0, W); y = random.randint(200, 1700)
            dr.line([(x, y), (x-12, y+40)], fill=(180, 200, 255, 80), width=3)
    elif condition == "Snowy":
        for _ in range(80):
            x = random.randint(0, W); y = random.randint(200, 1700); r = random.randint(6, 16)
            dr.ellipse([x-r, y-r, x+r, y+r], fill=(255, 255, 255, 110))
    elif condition == "Foggy":
        for y in [400, 600, 800, 1100]:
            dr.rectangle([0, y, W, y+70], fill=(255, 255, 255, 35))
    return img, dr

def make_dhun(duration=25.0, fps=44100):
    n = int(duration * fps)
    notes = [261.63, 293.66, 329.63, 392.00, 440.00, 523.25, 587.33, 659.25]
    sig = np.zeros(n)
    note_len = int(1.2 * fps)
    idx = 0; step = 0
    pattern = [0, 2, 4, 5, 4, 2, 1, 3, 5, 4, 3, 2, 0, 2, 4, 5]
    while idx + note_len < n:
        ni = pattern[step % len(pattern)]; freq = notes[ni]
        tt = np.linspace(0, 1.2, note_len); env = np.sin(np.pi * tt) ** 2
        note = np.sin(2*np.pi*freq*tt) * env * 0.12
        note += np.sin(2*np.pi*freq*2*tt) * env * 0.03
        sig[idx:idx+note_len] += note; idx += note_len; step += 1
    return np.clip(sig * 0.8, -0.9, 0.9)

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
        dr.rectangle([0,0,1080,190], fill=(255,200,0,255))
        dr.text((70,45), "WORLD WEATHER DAILY UPDATE", fill=(10,30,60), font=font(38, True))
        dr.text((70,105), "Today + Next 7 Days Forecast", fill=(60,60,60), font=font(28, False))
        txt_col = (20,40,80) if c=="Snowy" else (255,255,255)
        sub_col = (200,150,0) if c=="Snowy" else (255,200,0)
        dr.text((70,280), city.upper(), fill=txt_col, font=font(92, True))
        dr.text((70,400), country, fill=sub_col, font=font(52, True))
        dr.text((70,490), f"{dn_short(date)}  |  {df(date)}  |  Day {idx+1} / 7", fill=txt_col, font=font(38, True))
        dr.rounded_rectangle([70,620,1010,1250], radius=40, fill=(255,255,255,235))
        dr.text((140,880), f"{mx} C", fill=(10,30,60), font=font(130, True))
        dr.text((520,700), f"{c}", fill=(10,30,60), font=font(48, True))
        dr.text((520,790), f"Min: {mn} C", fill=(80,80,80), font=font(40, False))
        dr.text((520,860), f"Max: {mx} C", fill=(80,80,80), font=font(40, False))
        dr.text((520,930), f"Rain: {rain}%", fill=(0,120,255), font=font(40, True))
        dr.text((70,1350), "Sound On - Voice + Soft Music", fill=txt_col, font=font(34, True))
        for d in range(7):
            x = 70 + d*95
            col = (255,200,0) if d==idx else (80,110,160)
            dr.ellipse([x,1430,x+55,1485], fill=col)
        dr.text((70,1560), "Follow For Daily Weather", fill=txt_col, font=font(42, True))
        dr.text((70,1620), "Comment Your City >>", fill=sub_col, font=font(42, True))
        dr.text((70,1780), f"World Weather Daily Update  |  {date_str}", fill=(180,210,255) if c!="Snowy" else (100,130,170), font=font(28, False))
        fn = f"frame_{idx}.jpg"
        img.convert('RGB').save(fn, quality=92)
        frames.append(fn)
        if idx == 0:
            speak = f"{city} weather. Today, {dn(date)}, {c}. Maximum {mx} degrees, minimum {mn} degrees. Rain chance {rain} percent."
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
    dhun_clip = dhun_clip.volumex(0.35)
    final_audio = CompositeAudioClip([voice_audio, dhun_clip.set_duration(total_dur)])
    video = video.set_audio(final_audio)
    out = f"reel_{city.replace(' ','_')}.mp4"
    video.write_videofile(out, fps=24, codec="libx264", audio_codec="aac", logger=None)
    print(f"VIDEO BANI -> {out} SIZE={os.path.getsize(out)} WITH VOICE + DHUN")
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
    return f"{city} - {country} Weather | {date_str} + NEXT 7 DAYS | 6 AM Local Update\n\nToday: {t[1]}C Max / {t[2]}C Min - {t[4]}\nRain Chance: {t[3]}%\n\n7-Day Forecast:\n{lines}\n\nGood Morning {city}! Comment your city >> Follow for daily weather! Sound On! \n#Weather #{city.replace(' ','')} #WorldWeatherDailyUpdate #Mausam #WeatherToday #GoodMorning"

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
