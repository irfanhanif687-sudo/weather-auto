# SIRF POST - PHOTO WALI POST
import os, requests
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
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max,weathercode&forecast_days=7&timezone=auto"
    d = requests.get(url, timeout=15).json()['daily']
    days = []
    for i in range(7):
        days.append((d['time'][i], int(round(d['temperature_2m_max'][i])), int(round(d['temperature_2m_min'][i])), int(d['precipitation_probability_max'][i] or 0), weather_info(d['weathercode'][i], int(d['precipitation_probability_max'][i] or 0))))
    return days

def day_name(s):
    try: return datetime.strptime(s, "%Y-%m-%d").strftime("%a")
    except: return s
def day_full(s):
    try: return datetime.strptime(s, "%Y-%m-%d").strftime("%d %b")
    except: return s

def gradient_bg(w, h, top, bottom):
    img = Image.new('RGB', (w, h), top)
    draw = ImageDraw.Draw(img)
    for y in range(h):
        r = int(top[0] + (bottom[0]-top[0]) * y / h)
        g = int(top[1] + (bottom[1]-top[1]) * y / h)
        b = int(top[2] + (bottom[2]-top[2]) * y / h)
        draw.line([(0, y), (w, y)], fill=(r, g, b))
    return img

def make_image(city, country, days, date_str):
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
        fill = (255,200,0) if date == days[0][0] else (255,255,255)
        draw.rounded_rectangle([55, y, 1025, y+62], radius=16, fill=fill)
        draw.text((80, y+10), f"{day_name(date)}  {day_full(date)}", fill=(10,30,60), font=get_font(28, True))
        draw.text((390, y+10), f"{cond}", fill=(10,30,60), font=get_font(26, False))
        draw.text((720, y+10), f"{mn} - {mx} C", fill=(10,30,60), font=get_font(28, True))
        draw.text((880, y+10), f"Rain {rain}%", fill=(0,100,220), font=get_font(26, True))
        y += 72
    draw.text((55,1025), "Follow For Daily Weather  |  Comment Your City >>", fill=(255,255,255), font=get_font(28, True))
    fname = f"post_{city.replace(' ','_')}.jpg"
    img.save(fname, quality=95)
    return fname

def make_caption(city, country, days, date_str):
    today = days[0]
    lines = "\n".join([f"{day_name(d)} {day_full(d)}: {mn} - {mx} C | {c} | Rain {rain}%" for d,mx,mn,rain,c in days])
    return f"{city} - {country} Weather | {date_str} + NEXT 7 DAYS | 6 AM Local Update\n\nToday: {today[1]}C Max / {today[2]}C Min - {today[4]}\nRain Chance: {today[3]}%\n\n7-Day Forecast:\n{lines}\n\nGood Morning {city}! Comment your city >> Follow for daily weather!\n#Weather #{city.replace(' ','')} #WorldWeatherDailyUpdate #Mausam #WeatherToday #GoodMorning"

if __name__ == "__main__":
    page_id = os.getenv("PAGE_ID")
    token = os.getenv("PAGE_ACCESS_TOKEN")
    only = os.getenv("COUNTRY", "").strip()
    now_utc = datetime.now(timezone.utc)
    due = []
    for c in CITIES:
        if only and c[0].lower() != only.lower() and c[1].lower() != only.lower():
            continue
        if only:
            due.append(c)
        elif c[0] == "Delhi" and now_utc.hour == 0 and 25 <= now_utc.minute <= 45:
            due.append(c)
        elif not only and c[5] == now_utc.hour:
            due.append(c)
    if not due:
        print("Abhi kisi ka 6 AM nahi hai, koi post nahi hogi.")
        exit(0)
    for city, country, lat, lon, offset, utc_hour in due:
        date_str = (now_utc + timedelta(hours=offset)).strftime("%d %b %Y")
        print(f"=== POST {city} ===")
        days = get_weather_one(lat, lon)
        img = make_image(city, country, days, date_str)
        cap = make_caption(city, country, days, date_str)
        url = f"https://graph.facebook.com/v19.0/{page_id}/photos"
        with open(img, 'rb') as f:
            r = requests.post(url, data={"message": cap, "access_token": token}, files={"source": f})
        print(f"PHOTO {city} ->", r.text[:400])
    print("POST DONE")
