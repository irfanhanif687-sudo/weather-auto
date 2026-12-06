# V20 REEL - FINAL - Voice Slow + Pause Fix - Full Code
import os, requests, io, sys, traceback, time, random, subprocess, json
from datetime import datetime, timezone, timedelta
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
print("=== V20 REEL START - Slow Voice + Pause ===")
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
    if b: paths = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]
    else: paths = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "DejaVuSans.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"]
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
def make_gradient(condition, W=1080, H=1920):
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
def bg_photo(condition, W=1080, H=1920):
    if condition in _photo_cache: return _photo_cache[condition].copy()
    img = None
    for url in PHOTOS.get(condition, PHOTOS["Cloudy"]):
        try:
            r = requests.get(url, timeout=25, headers={"User-Agent": "Mozilla/5.0"})
            if r.status_code == 200 and len(r.content) > 10000:
                img = Image.open(io.BytesIO(r.content)).convert('RGB')
                print(f"REEL PHOTO OK -> {condition} SIZE={len(r.content)}"); break
        except Exception as e:
            print(f"REEL PHOTO FAIL {condition}: {e}"); continue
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
def make_reel_frame(city, country, days, date_str):
    W, H = 1080, 1920
    t_date, t_mx, t_mn, t_rain, t_c = days[0]
    bg = bg_photo(t_c, W, H)
    overlay = Image.new('RGBA', (W, H), (255,255,255,0))
    dr_o = ImageDraw.Draw(overlay)
    for y in range(H):
        alpha = int(8 + (45 * (y / H)))
        dr_o.line([(0,y),(W,y)], fill=(255,255,255,alpha))
    bg = Image.alpha_composite(bg.convert('RGBA'), overlay).convert('RGB')
    dr = ImageDraw.Draw(bg, 'RGBA')
    dr.rounded_rectangle([0,0,1080,110], radius=0, fill=(255,255,255,255))
    dr.text((40,32), "WORLD WEATHER  •  DAILY UPDATE", fill=(15,25,55), font=font(32, True))
    dr.text((820,34), date_str.upper(), fill=(0,110,255), font=font(28, True))
    dr.line([(0,110),(1080,110)], fill=(230,235,245), width=2)
    dr.rounded_rectangle([36,150,1044,980], radius=36, fill=(0,0,0,35))
    dr.rounded_rectangle([30,144,1038,974], radius=36, fill=(255,255,255,255))
    dr.text((70,180), city.upper(), fill=(15,25,55), font=font(72, True))
    dr.text((70,260), f"{country}  •  {df(t_date)}  •  6 AM Local", fill=(110,120,135), font=font(30, False))
    col = WEATHER_COLOR.get(t_c, (0,130,255))
    dr.ellipse([852,190,892,230], fill=col)
    dr.text((680,245), t_c, fill=(15,25,55), font=font(36, True))
    dr.text((70,310), f"{t_mx}°", fill=(15,25,55), font=font(230, True))
    dr.text((400,370), "C", fill=(110,120,135), font=font(70, True))
    dr.text((400,470), f"Min {t_mn}°  •  Max {t_mx}°", fill=(90,100,115), font=font(32, False))
    dr.rounded_rectangle([70,580,970,604], radius=12, fill=(235,240,248,255))
    fill_w = int(900 * max(0, min(100, t_rain)) / 100)
    if fill_w > 10: dr.rounded_rectangle([70,580,70+fill_w,604], radius=12, fill=(0,130,255,255))
    dr.text((70,625), f"Rain Chance  {t_rain}%", fill=(0,100,220), font=font(30, True))
    dr.text((70,675), f"Tip: {tip_for(t_c, t_rain)}", fill=(90,100,115), font=font(30, False))
    y0 = 1000
    dr.rounded_rectangle([30,y0,1038,1680], radius=30, fill=(255,255,255,255))
    dr.text((70,y0+20), "NEXT 7 DAYS", fill=(15,25,55), font=font(30, True))
    dr.text((820,y0+20), "RAIN", fill=(110,120,135), font=font(28, True))
    dr.line([(70,y0+65),(998,y0+65)], fill=(235,240,248), width=2)
    for i, (d_date, d_mx, d_mn, d_rain, d_c) in enumerate(days):
        y = y0 + 80 + i*78
        if i == 0: dr.rounded_rectangle([50,y-8,1018,y+58], radius=16, fill=(255,200,0,255))
        dr.text((70,y), f"{dn_short(d_date)}  {df(d_date)}", fill=(15,25,55), font=font(30, True))
        c2 = WEATHER_COLOR.get(d_c, (0,130,255))
        dr.ellipse([430,y+10,452,32], fill=c2)
        dr.text((465,y), d_c, fill=(60,70,85), font=font(30, False))
        dr.text((700,y), f"{d_mn} - {d_mx}° C", fill=(15,25,55), font=font(30, True))
        dr.text((880,y), f"Rain {d_rain}%", fill=(0,100,220) if d_rain>20 else (110,120,135), font=font(30, True))
    dr.rounded_rectangle([30,1700,1038,1760], radius=22, fill=(15,25,55,255))
    dr.text((70,1715), "Follow For Daily Weather   •   Comment Your City  >>", fill=(255,255,255), font=font(28, True))
    out = f"reel_{city.replace(' ','_')}.jpg"
    bg.convert('RGB').save(out, quality=95)
    print(f"REEL FRAME OK -> {out} SIZE={os.path.getsize(out)}")
    return out

# ===== VOICE - SLOW + THEHRAO WALA - YAHAN FIX HAI =====
def make_voice(city, country, days, date_str):
    try:
        from gtts import gTTS
        from pydub import AudioSegment
        from pydub.effects import speedup
        t = days[0]
        # Har line alag alag bolegi, beech me thehrao hoga
        lines = [
            f"Good morning {city}.",
            f"Today is {date_str}.",
            f"The weather in {city} is {t[4]}.",
            f"Maximum temperature {t[1]} degrees. Minimum temperature {t[2]} degrees.",
            f"Rain chance is {t[3]} percent.",
            f"{tip_for(t[4], t[3])}",
            f"Follow World Weather Daily Update. Comment your city.",
        ]
        print(f"VOICE LINES: {len(lines)} lines - Har line ke baad 0.9 sec thehrao")
        parts = []
        for idx, line in enumerate(lines):
            tmp = f"voice_part_{idx}.mp3"
            # slow=False pehle jaisa, lekin hum baad me speed slow karenge taake awaz kharab na ho
            gTTS(text=line, lang='en', slow=False).save(tmp)
            seg = AudioSegment.from_mp3(tmp)
            # Agar line chhoti hai to thora slow karo taake jaldi na bole
            # 0.92 speed = halki slow, natural lagegi
            try:
                seg = seg.speedup(playback_speed=0.92)
            except: pass
            parts.append(seg)
            # Har line ke baad thehrao - 900ms khamoshi
            parts.append(AudioSegment.silent(duration=900))
            try: os.remove(tmp)
            except: pass
        # Shuru me bhi 600ms thehrao taake video khulte hi awaz na aaye
        full = AudioSegment.silent(duration=600)
        for p in parts:
            full += p
        # Aakhir me 800ms thehrao
        full += AudioSegment.silent(duration=800)
        out = f"voice_{city.replace(' ','_')}.mp3"
        full.export(out, format="mp3")
        print(f"VOICE OK - Slow + Pause - Duration {len(full)/1000:.1f} sec -> {out}")
        return out
    except Exception as e:
        print(f"VOICE FAIL: {e}"); traceback.print_exc(); return None

def make_music(city, condition):
    try:
        # Soft pretty tune - agar music file nahi hai to sirf voice use hogi, koi error nahi
        from pydub import AudioSegment
        from pydub.generators import Sine
        # Halki si soft tune - 15 sec, bahut halki volume
        tone = Sine(440).to_audio_segment(duration=15000).fade_in(1000).fade_out(2000) - 32
        out = f"music_{city.replace(' ','_')}.mp3"
        tone.export(out, format="mp3")
        print(f"MUSIC OK - Soft tune -> {out}")
        return out
    except Exception as e:
        print(f"MUSIC FAIL - Sirf voice chalegi: {e}"); return None

def make_video(frame_path, voice_path, music_path, city):
    out = f"reel_{city.replace(' ','_')}.mp4"
    try:
        # Voice ki length ke hisab se video length - kam se kam 15 sec
        dur = 18
        if voice_path and os.path.exists(voice_path):
            try:
                from pydub import AudioSegment
                dur = max(15, int(len(AudioSegment.from_mp3(voice_path))/1000) + 2)
            except: dur = 18
        print(f"VIDEO BAN RAHA - Duration {dur} sec - Voice ke hisab se")
        if voice_path and os.path.exists(voice_path):
            if music_path and os.path.exists(music_path):
                # Voice 100%, Music sirf 12% - taake voice saaf sunai de
                cmd = ["ffmpeg", "-y", "-loop", "1", "-i", frame_path, "-i", voice_path, "-i", music_path, "-filter_complex", "[1:a]volume=1.0[v];[2:a]volume=0.12[m];[v][m]amix=inputs=2:duration=first[a]", "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-t", str(dur), "-pix_fmt", "yuv420p", "-vf", "scale=1080:1920", "-r", "30", "-c:a", "aac", "-shortest", out]
            else:
                cmd = ["ffmpeg", "-y", "-loop", "1", "-i", frame_path, "-i", voice_path, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-t", str(dur), "-pix_fmt", "yuv420p", "-vf", "scale=1080:1920", "-r", "30", "-c:a", "aac", "-shortest", out]
        else:
            cmd = ["ffmpeg", "-y", "-loop", "1", "-i", frame_path, "-t", str(dur), "-pix_fmt", "yuv420p", "-vf", "scale=1080:1920", "-r", "30", "-c:v", "libx264", out]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        if os.path.exists(out) and os.path.getsize(out) > 10000:
            print(f"VIDEO OK -> {out} SIZE={os.path.getsize(out)}")
            return out
        else:
            print(f"VIDEO FAIL: {r.stderr[-1000:]}"); return None
    except Exception as e:
        print(f"VIDEO ERROR: {e}"); traceback.print_exc(); return None

def upload_reel(page_id, token, video_path, caption_text):
    try:
        if not os.path.exists(video_path):
            print("ERROR: Video file nahi mili"); return {}
        print(f"REEL UPLOAD START - File={video_path} Size={os.path.getsize(video_path)}")
        # Step 1 - Start
        s = requests.post(f"https://graph.facebook.com/v19.0/{page_id}/video_reels", data={"access_token": token}, timeout=60)
        print("REEL START ->", s.text[:1000])
        sj = s.json()
        if "video_id" not in sj:
            print(f"REEL START FAIL: {sj}"); return sj
        vid = sj["video_id"]; up_url = sj["upload_url"]
        # Step 2 - Upload bytes
        with open(video_path, 'rb') as f:
            u = requests.post(up_url, headers={"Authorization": f"OAuth {token}", "offset": "0", "file_size": str(os.path.getsize(video_path))}, data=f, timeout=300)
        print("REEL UPLOAD ->", u.text[:1000])
        # Step 3 - Wait + Check
        for i in range(6):
            time.sleep(10)
            chk = requests.get(f"https://graph.facebook.com/v19.0/{vid}?fields=status,video_status&access_token={token}", timeout=30)
            print(f"REEL CHECK {i+1} ->", chk.text[:800])
            cj = chk.json()
            st = cj.get("status", {})
            if isinstance(st, dict) and st.get("video_status") in ["ready", "published"]:
                break
        # Step 4 - Publish
        p = requests.post(f"https://graph.facebook.com/v19.0/{page_id}/video_reels", data={"video_id": vid, "upload_phase": "finish", "video_state": "PUBLISHED", "description": caption_text, "access_token": token}, timeout=60)
        print("REEL PUBLISH ->", p.text[:1500])
        pj = p.json()
        if "id" in pj or pj.get("success"):
            print(f"REEL HO GAYA - ID={pj}")
        return pj
    except Exception as e:
        print(f"Reel error: {e}"); traceback.print_exc(); return {}
def caption_reel(city, country, days, date_str):
    t = days[0]
    lines = "\n".join([f"{dn_short(d)} {df(d)}: {mn} - {mx} C | {c} | Rain {rain}%" for d,mx,mn,rain,c in days])
    tip = tip_for(t[4], t[3])
    return f"{city} - {country} Weather | {date_str} + NEXT 7 DAYS | 6 AM Local Update\n\nToday: {t[1]}C Max / {t[2]}C Min - {t[4]}\nRain Chance: {t[3]}%\nTip: {tip}\n\n7-Day Forecast:\n{lines}\n\nGood Morning {city}! {tip} Comment your city >> Follow for daily weather!\n#Weather #{city.replace(' ','')} #WorldWeatherDailyUpdate #Mausam #WeatherToday #GoodMorning #WeatherForecast #Reels"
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
            print(f"=== REEL {city} ===")
            days = get_weather(lat, lon, off)
            if not days: print("Weather nahi mili, skip"); continue
            try: ds = datetime.strptime(days[0][0], "%Y-%m-%d").strftime("%d %b %Y")
            except: ds = (now + timedelta(hours=off)).strftime("%d %b %Y")
            cap = caption_reel(city, country, days, ds)
            try: frame = make_reel_frame(city, country, days, ds)
            except Exception as e:
                print(f"FRAME ERROR: {e}"); traceback.print_exc(); continue
            voice = make_voice(city, country, days, ds)
            music = make_music(city, days[0][4])
            video = make_video(frame, voice, music, city)
            if not video: print("Video nahi bana, skip"); continue
            upload_reel(pid, tok, video, cap); time.sleep(5)
        print("REEL DONE - SAB HO GAYA")
    except Exception as e:
        print(f"MAIN ERROR: {e}"); traceback.print_exc(); sys.exit(1)
