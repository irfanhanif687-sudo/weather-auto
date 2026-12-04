# FINAL V12 - ALL ERRORS FIXED - Photo Match + Voice + Dhun + No Crash
import os, requests, time, io, sys, traceback
from datetime import datetime, timezone, timedelta
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import numpy as np

print("=== V12 START - ALL ERRORS FIXED ===")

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

# ===== VERIFIED DIRECT PHOTOS - source.unsplash.com HATA DIYA (wo band hai) =====
# Har weather ki 3 photos - 1 fail to 2, 2 fail to 3
PHOTOS = {
    "Sunny": [
        "https://images.unsplash.com/photo-1470252649378-9c29740c9fa8?w=1080&q=80&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1507537297725-6d42b61f4c0e?w=1080&q=80&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1502082553048-f009c37129b9?w=1080&q=80&auto=format&fit=crop",
    ],
    "Partly Cloudy": [
        "https://images.unsplash.com/photo-1504609813442-a8924e83f76e?w=1080&q=80&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1534088568595-a066f410bcda?w=1080&q=80&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1501630834273-4b5604d2ee31?w=1080&q=80&auto=format&fit=crop",
    ],
    "Cloudy": [
        "https://images.unsplash.com/photo-1534088568595-a066f410bcda?w=1080&q=80&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1501630834273-4b5604d2ee31?w=1080&q=80&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1478860409698-8707f313ee8b?w=1080&q=80&auto=format&fit=crop",
    ],
    "Rainy": [
        "https://images.unsplash.com/photo-1428592953211-077101b2021b?w=1080&q=80&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1519692933481-e162a57d6721?w=1080&q=80&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1428592953211-077101b2021b?w=1080&q=80&auto=format&fit=crop",
    ],
    "Thunderstorm": [
        "https://images.unsplash.com/photo-1605727216801-e27ce1d0cc28?w=1080&q=80&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1534088568595-a066f410bcda?w=1080&q=80&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1428592953211-077101b2021b?w=1080&q=80&auto=format&fit=crop",
    ],
    "Snowy": [
        "https://images.unsplash.com/photo-1416431168657-a6d8f5c4f4e2?w=1080&q=80&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1517299321609-52687d1bc55a?w=1080&q=80&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1483664852095-d6cc6870702d?w=1080&q=80&auto=format&fit=crop",
    ],
    "Foggy": [
        "https://images.unsplash.com/photo-1483664852095-d6cc6870702d?w=1080&q=80&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1478860409698-8707f313ee8b?w=1080&q=80&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1534088568595-a066f410bcda?w=1080&q=80&auto=format&fit=crop",
    ],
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
    except:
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
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
        try:
            return ImageFont.truetype(p, s)
        except:
            continue
    try:
        return ImageFont.truetype("DejaVuSans.ttf", s)
    except:
        return ImageFont.load_default()

def get_weather(lat, lon):
    for attempt in range(3):
        try:
            url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max,weathercode&forecast_days=7&timezone=auto"
            r = requests.get(url, timeout=25)
            d = r.json()['daily']
            out = []
            for i in range(7):
                try: rain = int(d['precipitation_probability_max'][i] or 0)
                except: rain = 0
                out.append((d['time'][i], int(round(d['temperature_2m_max'][i])), int(round(d['temperature_2m_min'][i])), rain, cond(d['weathercode'][i], rain)))
            print(f"WEATHER MIL GAYI - {len(out)} din")
            return out
        except Exception as e:
            print(f"Weather try {attempt+1} fail: {e}")
            time.sleep(2)
    print("WEATHER NAHI MILI - 3 bar try kiya")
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

_photo_cache = {}
def make_gradient(condition, W=1080, H=1920):
    if condition == "Sunny": top, bot = (30,60,120), (255,150,60)
    elif condition == "Rainy": top, bot = (15,30,70), (30,90,160)
    elif condition == "Snowy": top, bot = (150,190,240), (245,248,255)
    elif condition == "Thunderstorm": top, bot = (10,10,30), (60,60,90)
    elif condition == "Foggy": top, bot = (100,110,120), (180,190,200)
    else: top, bot = (40,60,90), (120,150,180)
    img = Image.new('RGB', (W, H), top)
    dr0 = ImageDraw.Draw(img, 'RGBA')
    for y in range(H):
        t = y / H
        dr0.line([(0,y),(W,y)], fill=(int(top[0]+(bot[0]-top[0])*t), int(top[1]+(bot[1]-top[1])*t), int(top[2]+(bot[2]-top[2])*t)))
    return img

def bg_for_weather(condition):
    W, H = 1080, 1920
    if condition in _photo_cache:
        img = _photo_cache[condition].copy()
        print(f"PHOTO MATCH -> {condition} : cache se")
    else:
        img = None
        for url in PHOTOS.get(condition, PHOTOS["Cloudy"]):
            try:
                print(f"PHOTO TRY -> {condition} : {url[:60]}")
                r = requests.get(url, timeout=25, headers={"User-Agent": "Mozilla/5.0"}, allow_redirects=True)
                if r.status_code == 200 and len(r.content) > 10000:
                    img = Image.open(io.BytesIO(r.content)).convert('RGB')
                    print(f"PHOTO MATCH OK -> {condition} SIZE={len(r.content)}")
                    break
                else:
                    print(f"PHOTO FAIL status {r.status_code} size {len(r.content)} - agli photo try")
            except Exception as e:
                print(f"PHOTO FAIL {condition}: {e} - agli photo try")
                continue
        if img is None:
            print(f"PHOTO SAB FAIL {condition} - gradient use kar rahe hain, reel rukegi nahi")
            img = make_gradient(condition, W, H)
        else:
            try:
                w, h = img.size
                scale = max(W/w, H/h)
                img = img.resize((int(w*scale), int(h*scale)), Image.LANCZOS)
                left = (img.size[0]-W)//2; top_y = (img.size[1]-H)//2
                img = img.crop((left, top_y, left+W, top_y+H))
                img = ImageEnhance.Color(img).enhance(1.15)
                img = ImageEnhance.Contrast(img).enhance(1.05)
            except Exception as e:
                print(f"Photo resize fail: {e} - gradient")
                img = make_gradient(condition, W, H)
            _photo_cache[condition] = img.copy()
    try:
        overlay = Image.new('RGBA', (W, H), (0,0,0,0))
        dr_o = ImageDraw.Draw(overlay)
        for y in range(H):
            alpha = int(40 + (110 * (y / H)))
            dr_o.line([(0, y), (W, y)], fill=(0, 0, 20, alpha))
        img = Image.alpha_composite(img.convert('RGBA'), overlay).convert('RGB')
    except Exception as e:
        print(f"Overlay fail: {e}")
    dr = ImageDraw.Draw(img, 'RGBA')
    return img, dr

def make_dhun(duration=25.0, fps=44100):
    try:
        n = int(duration * fps)
        if n <= 0: n = int(3.0 * fps)
        sig = np.zeros(n)
        chords = {'C': [261.63, 329.63, 392.00], 'G': [246.94, 293.66, 392.00], 'Am': [220.00, 261.63, 329.63], 'F': [174.61, 220.00, 261.63, 329.63]}
        prog = ['C', 'G', 'Am', 'F', 'C', 'G', 'Am', 'F']
        chord_len = int(2.6 * fps)
        idx = 0
        for ch in prog:
            if idx + chord_len >= n: break
            notes = chords[ch]
            tt = np.linspace(0, 2.6, chord_len)
            env_pad = np.sin(np.pi * tt / 2.6) ** 1.2 * 0.018
            for f in notes:
                sig[idx:idx+chord_len] += np.sin(2*np.pi*f*tt) * env_pad
            arp_len = int(0.65 * fps)
            for a in range(4):
                s = idx + a * arp_len
                if s + arp_len >= n: break
                f = notes[a % len(notes)] * 2
                t2 = np.linspace(0, 0.65, arp_len)
                env2 = np.exp(-t2*2.5) * (1 - np.exp(-t2*30))
                sig[s:s+arp_len] += np.sin(2*np.pi*f*t2) * env2 * 0.05
                sig[s:s+arp_len] += np.sin(2*np.pi*f*2*t2) * env2 * 0.008
            idx += chord_len
        echo = np.zeros_like(sig)
        if len(sig) > 8000: echo[8000:] = sig[:-8000] * 0.12
        sig = sig + echo
        fade = int(1.2 * fps)
        if len(sig) > fade*2:
            sig[:fade] *= np.linspace(0, 1, fade)
            sig[-fade:] *= np.linspace(1, 0, fade)
        return np.clip(sig * 0.85, -0.9, 0.9)
    except Exception as e:
        print(f"Dhun fail: {e} - khamosh dhun")
        return np.zeros(int(duration*44100))

def make_voice(text, idx):
    try:
        from gtts import gTTS
        fn = f"voice_{idx}.mp3"
        if os.path.exists(fn): os.remove(fn)
        tts = gTTS(text=text, lang='en', slow=False)
        tts.save(fn)
        if os.path.exists(fn) and os.path.getsize(fn) > 1000:
            print(f"VOICE OK -> {text[:50]}")
            return fn
        print("Voice file choti hai - fail")
        return None
    except Exception as e:
        print(f"Voice fail: {e} - reel bina voice ke nahi rukegi")
        return None

def make_video(city, country, days, date_str):
    # FIX: moviepy import dono tarike se
    try:
        from moviepy.editor import ImageClip, concatenate_videoclips, AudioFileClip, concatenate_audioclips, CompositeAudioClip
        from moviepy.audio.AudioClip import AudioArrayClip
        print("moviepy.editor OK")
    except Exception as e1:
        print(f"moviepy.editor fail {e1} - doosra tarika try")
        from moviepy import ImageClip, concatenate_videoclips, AudioFileClip, concatenate_audioclips, CompositeAudioClip
        from moviepy.audio.AudioClip import AudioArrayClip

    frames = []; audio_clips = []
    for idx, (date, mx, mn, rain, c) in enumerate(days):
        print(f"FRAME {idx+1}/7 -> {city} {date} Weather={c} - Photo bhi {c} wali")
        try:
            img, dr = bg_for_weather(c)
        except Exception as e:
            print(f"BG fail {e} - gradient")
            img = make_gradient(c); dr = ImageDraw.Draw(img, 'RGBA')
        try:
            dr.rectangle([0,0,1080,110], fill=(0,0,0,70))
            dr.text((60,32), "WORLD WEATHER DAILY UPDATE", fill=(255,255,255), font=font(30, True))
            dr.text((780,32), date_str, fill=(255,200,0), font=font(28, True))
            dr.rounded_rectangle([60,170,620,230], radius=30, fill=(0,0,0,60))
            dr.text((90,182), "TODAY + 7 DAYS  •  6 AM LOCAL", fill=(255,255,255), font=font(26, True))
            dr.rounded_rectangle([50,950,1030,1400], radius=36, fill=(0,0,0,50))
            dr.rounded_rectangle([50,930,1030,1380], radius=36, fill=(255,255,255,250))
            dr.text((110,970), city.upper(), fill=(15,25,55), font=font(70, True))
            dr.text((110,1050), f"{country}  •  {dn_short(date)}  •  {df(date)}", fill=(110,110,110), font=font(30, False))
            dr.text((110,1130), f"{mx}°", fill=(15,25,55), font=font(140, True))
            dr.text((520,1150), c, fill=(15,25,55), font=font(44, True))
            dr.text((520,1220), f"Min {mn}°  •  Max {mx}°", fill=(90,90,90), font=font(30, False))
            dr.rounded_rectangle([110,1310,930,1332], radius=11, fill=(230,235,245,255))
            fill_w = int(820 * max(0, min(100, rain)) / 100)
            if fill_w > 10:
                dr.rounded_rectangle([110,1310,110+fill_w,1332], radius=11, fill=(0,130,255,255))
            dr.text((110,1345), f"Rain Chance {rain}%", fill=(0,100,220), font=font(28, True))
            for d in range(7):
                d_date, d_mx, d_mn, d_rain, d_c = days[d]
                x = 60 + d*140
                bgc = (255,200,0,255) if d == idx else (255,255,255,220)
                dr.rounded_rectangle([x,1430,x+125,1580], radius=20, fill=bgc)
                dr.ellipse([x+45,1450,x+80,1485], fill=(0,130,255,255) if d!=idx else (255,255,255,255))
                dr.text((x+25,1495), dn_short(d_date), fill=(10,20,50), font=font(24, True))
                dr.text((x+25,1525), f"{d_mx}°", fill=(10,20,50), font=font(26, True))
            dr.rounded_rectangle([60,1650,550,1710], radius=30, fill=(255,200,0,255))
            dr.text((90,1665), "Follow For Daily Weather", fill=(10,20,50), font=font(28, True))
            dr.text((60,1730), "Comment Your City  >>", fill=(255,255,255), font=font(32, True))
        except Exception as e:
            print(f"Draw fail frame {idx}: {e}")
            traceback.print_exc()
        fn = f"frame_{idx}.jpg"
        try:
            img.convert('RGB').save(fn, quality=92)
        except Exception as e:
            print(f"Frame save fail: {e}")
            continue
        frames.append(fn)
        if idx == 0:
            speak = f"{city} weather. Today, {dn(date)}, {c}. Maximum {mx} degrees, minimum {mn} degrees. Rain chance {rain} percent. {tip_for(c, rain)}"
        else:
            speak = f"{dn(date)}, {c}. Maximum {mx} degrees, minimum {mn} degrees. Rain {rain} percent."
        voice_file = make_voice(speak, idx)
        added = False
        if voice_file and os.path.exists(voice_file):
            try:
                ac = AudioFileClip(voice_file)
                # FIX: duration 3 se 4.5 ke beech - na zyada lambi na choti
                ac = ac.set_duration(min(max(ac.duration, 3.0), 4.5))
                audio_clips.append(ac)
                added = True
            except Exception as e:
                print(f"Audio clip fail: {e}")
        if not added:
            # FIX: Voice fail to bhi khamosh 3 sec - reel rukegi nahi
            snd = np.zeros((int(3.0*44100), 1)) * 0.01
            audio_clips.append(AudioArrayClip(snd, fps=44100))
    if not frames:
        raise Exception("Koi frame nahi bana - video nahi ban sakti")
    clips = []
    for i, f in enumerate(frames):
        dur = audio_clips[i].duration if i < len(audio_clips) else 3.0
        if dur is None or dur <= 0: dur = 3.0
        clips.append(ImageClip(f).set_duration(dur))
    video = concatenate_videoclips(clips, method="compose")
    voice_audio = concatenate_audioclips(audio_clips)
    total_dur = voice_audio.duration
    if total_dur is None or total_dur <= 0: total_dur = len(frames)*3.0
    print(f"TOTAL DURATION = {total_dur} sec")
    dhun_sig = make_dhun(duration=total_dur, fps=44100)
    dhun_clip = AudioArrayClip(dhun_sig.reshape(-1, 1), fps=44100)
    dhun_clip = dhun_clip.volumex(0.35)
    final_audio = CompositeAudioClip([voice_audio, dhun_clip.set_duration(total_dur)])
    video = video.set_audio(final_audio)
    out = f"reel_{city.replace(' ','_')}.mp4"
    video.write_videofile(out, fps=24, codec="libx264", audio_codec="aac", logger=None)
    if not os.path.exists(out) or os.path.getsize(out) < 10000:
        raise Exception(f"Video file kharab hai size={os.path.getsize(out) if os.path.exists(out) else 0}")
    print(f"VIDEO OK -> {out} SIZE={os.path.getsize(out)}")
    return out

def check_status(video_id, token):
    for i in range(10):
        time.sleep(30)
        try:
            r = requests.get(f"https://graph.facebook.com/v19.0/{video_id}?fields=status&access_token={token}", timeout=20)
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
            print(f"Status check error: {e}")
    print("STATUS CHECK KHATAM - 15 min baad Reels me dekho")
    return True

def post_reel(page_id, token, video_path, caption):
    try:
        if not page_id or not token:
            print("ERROR: PAGE_ID ya TOKEN khali hai - Secrets check karo")
            return {}
        if not os.path.exists(video_path):
            print(f"ERROR: Video file nahi mili {video_path}")
            return {}
        print(f"PAGE_ID={page_id} VIDEO={video_path} SIZE={os.path.getsize(video_path)}")
        url = f"https://graph.facebook.com/v19.0/{page_id}/video_reels"
        r1 = requests.post(url, data={"upload_phase": "start", "access_token": token}, timeout=30)
        print("REEL START ->", r1.text[:1000])
        j1 = r1.json()
        vid = j1.get("video_id"); up = j1.get("upload_url")
        if not vid or not up:
            print("REEL START FAIL - PAGE_ID 1538502566002819 hai? TOKEN Page wala hai? Secrets check karo")
            print("Full error:", j1)
            return {}
        with open(video_path, 'rb') as f: data = f.read()
        print(f"UPLOAD KAR RAHE HAIN - SIZE={len(data)} VIDEO_ID={vid}")
        headers = {"Authorization": f"OAuth {token}", "file_size": str(len(data)), "offset": "0"}
        r2 = requests.post(up, data=data, headers=headers, timeout=120)
        print("REEL UPLOAD ->", r2.status_code, r2.text[:1000])
        if r2.status_code != 200 and r2.status_code != 201:
            print("UPLOAD FAIL - dobara try nahi, token check karo")
            return {}
        r3 = requests.post(url, data={"upload_phase": "finish", "video_id": vid, "description": caption, "video_state": "PUBLISHED", "access_token": token}, timeout=30)
        print("REEL FINISH ->", r3.text[:1000])
        j3 = r3.json()
        if j3.get("success") == True:
            print("REEL HO GAYI - AB STATUS CHECK")
            check_status(vid, token)
            return j3
        print("FINISH FAIL:", j3)
        return j3
    except Exception as e:
        print(f"Reel error: {e}")
        traceback.print_exc()
        return {}

def caption(city, country, days, date_str):
    t = days[0]
    lines = "\n".join([f"{dn_short(d)} {df(d)}: {mn} - {mx} C | {c} | Rain {rain}%" for d,mx,mn,rain,c in days])
    tip = tip_for(t[4], t[3])
    return f"{city} - {country} Weather | {date_str} + NEXT 7 DAYS | 6 AM Local Update\n\nToday: {t[1]}C Max / {t[2]}C Min - {t[4]}\nRain Chance: {t[3]}%\nTip: {tip}\n\n7-Day Forecast:\n{lines}\n\nGood Morning {city}! {tip} Comment your city >> Follow for daily weather!\n#Weather #{city.replace(' ','')} #WorldWeatherDailyUpdate #Mausam #WeatherToday #GoodMorning #WeatherForecast"

if __name__ == "__main__":
    try:
        pid = os.getenv("PAGE_ID"); tok = os.getenv("PAGE_ACCESS_TOKEN"); only = (os.getenv("COUNTRY", "") or "").strip()
        print(f"PAGE_ID={pid} COUNTRY_INPUT={only} TOKEN_HAI={'YES' if tok else 'NO'}")
        if not pid or not tok:
            print("ERROR: Secrets me PAGE_ID / PAGE_ACCESS_TOKEN nahi hai - pehle Secrets lagao")
            sys.exit(1)
        now = datetime.now(timezone.utc); due = []
        for c in CITIES:
            if only:
                if c[0].lower()==only.lower() or c[1].lower()==only.lower(): due.append(c)
            elif c[0]=="Delhi" and now.hour==0 and 25<=now.minute<=45: due.append(c)
            elif not only and c[5]==now.hour: due.append(c)
        print(f"DUE: {[x[0] for x in due]} UTC {now.strftime('%H:%M')}")
        if not due:
            print("Abhi kisi ka 6 AM nahi hai - manual run me COUNTRY likhna zaroori hai")
            sys.exit(0)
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
                print(f"VIDEO BANANE ME ERROR: {e}")
                traceback.print_exc()
                continue
            post_reel(pid, tok, v, cap)
            time.sleep(5)
        print("REEL DONE - SAB HO GAYA")
    except Exception as e:
        print(f"MAIN ERROR: {e}")
        traceback.print_exc()
        sys.exit(1)
