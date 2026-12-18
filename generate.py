from datetime import datetime
from zoneinfo import ZoneInfo
import requests
from PIL import Image, ImageDraw, ImageFont

# Météo Montréal (gratuit, sans clé API)
url = "https://api.open-meteo.com/v1/forecast?latitude=45.50&longitude=-73.57&current=temperature_2m,weather_code&daily=temperature_2m_max,temperature_2m_min&timezone=America/Toronto"
data = requests.get(url, timeout=10).json()
temp = data["current"]["temperature_2m"]
t_max = data["daily"]["temperature_2m_max"][0]
t_min = data["daily"]["temperature_2m_min"][0]

# Résolution exacte Kobo Nia : 758 x 1024 (fond blanc)
img = Image.new("L", (758, 1024), 255)
draw = ImageDraw.Draw(img)

# Police par défaut agrandie (fonctionne sans fichier .ttf externe)
font_big = ImageFont.load_default(size=120)
font_med = ImageFont.load_default(size=48)
font_small = ImageFont.load_default(size=36)

now = datetime.now(ZoneInfo("America/Toronto"))

# Dessin du tableau de bord
draw.text((60, 80), now.strftime("%H:%M"), fill=0, font=font_big)
draw.text((60, 230), now.strftime("%A %d %B %Y").capitalize(), fill=0, font=font_small)
draw.line([(60, 310), (698, 310)], fill=0, width=4)

draw.text((60, 370), "Montréal", fill=0, font=font_med)
draw.text((60, 440), f"{temp}°C", fill=0, font=font_big)
draw.text((60, 600), f"Min : {t_min}°C   |   Max : {t_max}°C", fill=0, font=font_small)

img.save("dashboard.png")
