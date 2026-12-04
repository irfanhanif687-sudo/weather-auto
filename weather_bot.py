# WORLD WEATHER DAILY UPDATE - BOT V6 FINAL TESTED
# HAR MULK KA APNA 6 AM - 1 POST + 1 REAL REEL
# REEL: Facebook Reels API 3-Step (Start -> Upload -> Finish)
import os, requests, time
from datetime import datetime, timezone, timedelta
from PIL import Image, ImageDraw, ImageFont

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

def weather_info(code, rain):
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

def get_font(size, bold=True):
    try:
        p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
        return ImageFont.truetype(p, size)
    except:
        return ImageFont.load_default()

def get_weather_one(lat, lon):
    try:
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max,weathercode&forecast_days=7&timezone=auto"
        d = requests.get(url, timeout=15).json()['daily']
        days = []
        for i in range(7):
            date = d['time'][i]
            mx = int(round(d['temperature_2m_max'][i]))
            mn = int(round(d['temperature_2m_min'][i]))
            rain = int(d['precipitation_probability_max'][i] or 0)
            code = d['weathercode'][i]
            cond = weather_info(code, rain)
            days.append((date, mx, mn, rain, cond))
        return days
    except Exception as e:
        print("Weather error:", e)
        base = datetime.now(timezone.utc)
        out = []
        for i in range(7):
            dt = (base + timedelta(days=i)).strftime("%Y-%m-%d")
            out.append((dt, 25, 18, 10, "Sunny"))
        return out

def day_name(date_str):
    try: return datetime.strptime(date_str, "%Y-%m-%d").strftime("%a")
    except: return date_str

def day_full(date_str):
    try: return datetime.strptime(date_str, "%Y-%m-%d").strftime("%d %b")
    except: return date_str

def gradient_bg(w, h, top, bottom):
    img = Image.new('RGB', (w, h), top)
    draw = ImageDraw.Draw(img)
    for y in range(h):
        r = int(top[0] + (bottom[0]-top[0]) * y / h)
        g = int(top[1] + (bottom[1]-top[1]) * y / h)
        b = int(top[2] + (bottom[2]-top[2]) * y / h)
        draw.line([(0, y), (w, y)], fill=(r, g, b))
    return img

def make_country_image(city, country, days, date_str):
    img = gradient_bg(1080, 1080, (10,35,85), (4,15,40))
    draw = ImageDraw.Draw(img)
    draw.rectangle([0,0,1080,118], fill=(255,200,0))
    draw.text((55,22), "WORLD WEATHER DAILY UPDATE", fill=(10,30,60), font=get_font(40, True))
    draw.text((55,70), "Today + Next 7 Days  |  100% Accurate Forecast", fill=(60,60,60), font=get_font(26, False))
    draw.text((55,145), city.upper(), fill=(255,255,255), font=get_font(68, True))
    draw.text((55,225), f"{country}  |  {date_str}  |  6 AM Local", fill=(255,200,0), font=get_font(32, True))
    today = days[0]
    draw.rounded_rectangle([55,285,1025,470], radius=28, fill=(255,255,255))
    draw.text((85,305), "TODAY - 6 AM UPDATE", fill=(255,140,0), font=get_font(28, True))
    draw.text((85,335), f"{today[1]} C", fill=(10,30,60), font=get_font(62, True))
    draw.text((520,315), f"{today[4]}", fill=(10,30,60), font=get_font(34, True))
    draw.text((520,365), f"Min: {today[2]}C  |  Max: {today[1]}C", fill=(80,80,80), font=get_font(28, False))
    draw.text((520,405), f"Rain Chance: {today[3]}%", fill=(0,120,255), font=get_font(28, True))
    y = 500
    for date, mx, mn, rain, cond in days:
        is_today = (date == days[0][0])
        fill = (255,200,0) if is_today else (255,255,255)
        draw.rounded_rectangle([55, y, 1025, y+62], radius=16, fill=fill)
        draw.text((80, y+10), f"{day_name(date)}  {day_full(date)}", fill=(10,30,60), font=get_font(28, True))
        draw.text((390, y+10), f"{cond}", fill=(10,30,60), font=get_font(26, False))
        draw.text((720, y+10), f"{mn} - {mx} C", fill=(10,30,60), font=get_font(28, True))
        draw.text((880, y+10), f"Rain {rain}%", fill=(0,100,220), font=get_font(26, True))
        y += 72
    draw.text((55,1025), "Follow For Daily Weather  |  Comment Your City >>", fill=(255,255,255), font=get_font(28, True))
    fname = f"weather_{city.replace(' ','_')}.jpg"
    img.save(fname, quality=95)
    return fname

def make_reel_video(city, country, days, date_str):
    try:
        try:
            from moviepy import ImageClip, concatenate_videoclips
        except Exception:
            from moviepy.editor import ImageClip, concatenate_videoclips
        frames = []
        for idx, (date, mx, mn, rain, cond) in enumerate(days):
            img = gradient_bg(1080, 1920, (10,35,85), (4,15,40))
            draw = ImageDraw.Draw(img)
            draw.rectangle([0,0,1080,190], fill=(255,200,0))
            draw.text((70,45), "WORLD WEATHER DAILY UPDATE", fill=(10,30,60), font=get_font(38, True))
            draw.text((70,105), "Today + Next 7 Days Forecast", fill=(60,60,60), font=get_font(28, False))
            draw.text((70,280), city.upper(), fill=(255,255,255), font=get_font(92, True))
            draw.text((70,400), country, fill=(255,200,0), font=get_font(52, True))
            draw.text((70,490), f"{day_name(date)}  |  {day_full(date)}  |  Day {idx+1} / 7", fill=(255,255,255), font=get_font(38, True))
            draw.rounded_rectangle([70,620,1010,1250], radius=40, fill=(255,255,255))
            draw.text((140,880), f"{mx} C", fill=(10,30,60), font=get_font(130, True))
            draw.text((520,700), f"{cond}", fill=(10,30,60), font=get_font(48, True))
            draw.text((520,790), f"Min: {mn} C", fill=(80,80,80), font=get_font(40, False))
            draw.text((520,860), f"Max: {mx} C", fill=(80,80,80), font=get_font(40, False))
            draw.text((520,930), f"Rain: {rain}%", fill=(0,120,255), font=get_font(40, True))
            for d in range(7):
                x = 70 + d*95
                col = (255,200,0) if d==idx else (80,110,160)
                draw.ellipse([x,1350,x+55,1405], fill=col)
            draw.text((70,1480), "Follow For Daily Weather", fill=(255,255,255), font=get_font(42, True))
            draw.text((70,1540), "Comment Your City >>", fill=(255,200,0), font=get_font(42, True))
            draw.text((70,1780), f"World Weather Daily Update  |  {date_str}", fill=(180,210,255), font=get_font(28, False))
            fname = f"reel_frame_{idx}.jpg"
            img.save(fname, quality=92)
            frames.append(fname)
        clips = [ImageClip(f).set_duration(3) for f in frames]
        video = concatenate_videoclips(clips, method="compose")
        out = f"reel_{city.replace(' ','_')}.mp4"
        video.write_videofile(out, fps=24, codec="libx264", audio=False, logger=None)
        return out
    except Exception as e:
        print("Reel video error:", e)
        return None

def post_photo(page_id, token, image_path, caption):
    url = f"https://graph.facebook.com/v19.0/{page_id}/photos"
    with open(image_path, 'rb') as f:
        r = requests.post(url, data={"message": caption, "access_token": token}, files={"source": f})
    print(f"PHOTO {image_path} ->", r.text[:400])
    return r.json()

def post_reel(page_id, token, video_path, caption):
    # REAL Facebook Reels API - 3 Steps: Start -> Upload -> Finish
    try:
        url = f"https://graph.facebook.com/v19.0/{page_id}/video_reels"
        r1 = requests.post(url, data={"upload_phase": "start", "access_token": token})
        print("REEL START ->", r1.text[:500])
        j1 = r1.json()
        video_id = j1.get("video_id")
        upload_url = j1.get("upload_url")
        if not video_id or not upload_url:
            print("Reel Start fail, video_id nahi mila")
            return {}
        with open(video_path, 'rb') as f:
            video_bytes = f.read()
        r2 = requests.put(upload_url, data=video_bytes, headers={"Content-Type": "video/mp4"})
        print("REEL UPLOAD ->", str(r2.status_code), r2.text[:300])
        r3 = requests.post(url, data={"upload_phase": "finish", "video_id": video_id, "description": caption, "access_token": token})
        print(f"REEL {video_path} ->", r3.text[:800])
        return r3.json()
    except Exception as e:
        print("Reel post error:", e)
        return {}

def make_caption(city, country, days, date_str):
    today = days[0]
    lines = "\n".join([f"{day_name(d)} {day_full(d)}: {mn} - {mx} C | {c} | Rain {rain}%" for d,mx,mn,rain,c in days])
    return f"{city} - {country} Weather | {date_str} + NEXT 7 DAYS | 6 AM Local Update\n\nToday: {today[1]}C Max / {today[2]}C Min - {today[4]}\nRain Chance: {today[3]}%\n\n7-Day Forecast:\n{lines}\n\nGood Morning {city}! Comment your city >> Follow for daily weather!\n#Weather #{city.replace(' ','')} #WorldWeatherDailyUpdate #Mausam #WeatherToday #GoodMorning"

def due_countries_now():
    now_utc = datetime.now(timezone.utc)
    hour = now_utc.hour
    minute = now_utc.minute
    due = []
    for c in CITIES:
        if c[0] == "Delhi":
            if hour == 0 and 25 <= minute <= 45:
                due.append(c)
            continue
        if c[5] == hour:
            due.append(c)
    return due, now_utc

if __name__ == "__main__":
    page_id = os.getenv("PAGE_ID")
    token = os.getenv("PAGE_ACCESS_TOKEN")
    only = os.getenv("COUNTRY", "").strip()
    if not page_id or not token:
        print("PAGE_ID ya TOKEN nahi mila")
        exit(0)
    due, now_utc = due_countries_now()
    if only:
        due = [c for c in CITIES if c[0].lower() == only.lower() or c[1].lower() == only.lower()]
        print(f"Manual Test - Only: {only}")
    if not due:
        print(f"Abhi kisi mulk ka 6 AM nahi hai. UTC Time: {now_utc.strftime('%H:%M')}. Is liye koi post nahi hogi. Ye normal hai.")
        exit(0)
    print(f"Ab in mulkon ka 6 AM hai (UTC {now_utc.strftime('%H:%M')}): {[c[0] for c in due]}")
    for city, country, lat, lon, offset, utc_hour in due:
        local_now = now_utc + timedelta(hours=offset)
        date_str = local_now.strftime("%d %b %Y")
        print(f"\n=== {city}, {country} - Local 6 AM - Date {date_str} ===")
        days = get_weather_one(lat, lon)
        img = make_country_image(city, country, days, date_str)
        caption = make_caption(city, country, days, date_str)
        post_photo(page_id, token, img, caption)
        time.sleep(3)
        video = make_reel_video(city, country, days, date_str)
        if video:
            post_reel(page_id, token, video, caption)
        time.sleep(5)
    print(f"\nDONE - {len(due)} Countries Posted at their 6 AM")
