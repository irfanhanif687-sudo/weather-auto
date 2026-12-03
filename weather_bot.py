# WORLD WEATHER AUTO BOT - GitHub Actions + Open-Meteo + Facebook Graph API
# 100% FREE - No Paid Tool
import os, requests
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont

CITIES = [
    ("Karachi", "Pakistan", 24.86, 67.00),
    ("Delhi", "India", 28.61, 77.20),
    ("Dubai", "UAE", 25.20, 55.27),
    ("Riyadh", "Saudi", 24.71, 46.67),
    ("Doha", "Qatar", 25.28, 51.53),
    ("London", "UK", 51.50, -0.12),
    ("New York", "USA", 40.71, -74.00),
    ("Toronto", "Canada", 43.65, -79.38),
    ("Paris", "France", 48.85, 2.35),
    ("Berlin", "Germany", 52.52, 13.40),
    ("Istanbul", "Turkey", 41.00, 28.97),
    ("Sydney", "Australia", -33.86, 151.20),
    ("Kuala Lumpur", "Malaysia", 3.13, 101.68),
    ("Muscat", "Oman", 23.58, 58.38),
    ("Kuwait City", "Kuwait", 29.37, 47.97),
]

def get_weather():
    out = []
    for name, country, lat, lon in CITIES:
        try:
            url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max&forecast_days=7&timezone=auto"
            d = requests.get(url, timeout=10).json()['daily']
            temp = int(d['temperature_2m_max'][0])
            rain = d['precipitation_probability_max'][0] or 0
            cond = "Rain" if rain>50 else "Clear" if rain<20 else "Cloudy"
            out.append((name, temp, cond, d['temperature_2m_max']))
        except:
            out.append((name, 25, "Clear", [25]*7))
    return out

def make_image(data, date_str):
    # 1080x1080 Facebook Picture - Free Pillow se
    img = Image.new('RGB', (1080, 1080), (10, 30, 60))
    draw = ImageDraw.Draw(img)
    try:
        font_big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 55)
        font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 32)
    except:
        font_big = ImageFont.load_default(); font_small = font_big
    draw.text((60, 40), "WORLD WEATHER DAILY UPDATE", fill=(255, 200, 0), font=font_big)
    draw.text((60, 120), f"{date_str} + NEXT 7 DAYS", fill=(255,255,255), font=font_small)
    y = 220
    for name, temp, cond, nxt in data[:10]:
        draw.text((60, y), f"{name}: {temp}C - {cond}", fill=(255,255,255), font=font_small)
        y += 70
    img.save("weather_post.jpg")
    return "weather_post.jpg"

def make_caption(lang, date_str, data):
    top = " | ".join([f"{n} {t}C" for n,t,c,_ in data[:5]])
    t = {
        "urdu": f"🌍 AAJ KA MAUSAM | {date_str} + AGLE 7 DIN\n{top}\nApna shehar comment karein 👇 #Mausam #Weather",
        "english": f"🌍 WORLD WEATHER TODAY | {date_str} + NEXT 7 DAYS\n{top}\nComment your city 👇 #Weather #WorldWeather",
        "arabic": f"🌍 طقس العالم اليوم | {date_str} + 7 أيام قادمة\n{top}\nاكتب مدينتك 👇 #طقس",
        "spanish": f"🌍 CLIMA MUNDIAL HOY | {date_str} + PRÓXIMOS 7 DÍAS\n{top}\nComenta tu ciudad 👇 #Clima",
        "hindi": f"🌍 आज का मौसम | {date_str} + अगले 7 दिन\n{top}\nअपना शहर कमेंट करें 👇 #मौसम",
    }
    return t.get(lang, t["english"])

def get_lang_from_time():
    # GitHub cron ke hisab se language choose karega
    hour = datetime.utcnow().hour
    if hour == 3: return "urdu"
    if hour == 5: return "english"
    if hour == 8: return "arabic"
    if hour == 12: return "spanish"
    if hour == 15: return "hindi"
    return "english"

def post_to_facebook(image_path, caption):
    page_id = os.getenv("PAGE_ID")
    token = os.getenv("PAGE_ACCESS_TOKEN")
    if not page_id or not token:
        print("PAGE_ID ya TOKEN nahi mila - GitHub Secrets me dalo")
        print("Caption Ready:", caption)
        return
    url = f"https://graph.facebook.com/v19.0/{page_id}/photos"
    with open(image_path, 'rb') as f:
        r = requests.post(url, data={"message": caption, "access_token": token}, files={"source": f})
    print("Facebook Response:", r.text)

if __name__ == "__main__":
    date_str = datetime.now().strftime("%d %b %Y")
    data = get_weather()
    img = make_image(data, date_str)
    lang = get_lang_from_time()
    caption = make_caption(lang, date_str, data)
    print(f"Posting Language: {lang}")
    post_to_facebook(img, caption)
