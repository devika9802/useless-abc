import ephem
from datetime import datetime
import matplotlib.pyplot as plt
import requests
from PIL import Image
from io import BytesIO

# Step 1: Get today's moon phase
today = datetime.utcnow()
moon = ephem.Moon(today)
phase = moon.phase  # percentage illumination

# Step 2: Map phase to mood
def moon_mood(phase):
    if phase < 1:
        return "New Moon 🌑 - Calm and introspective"
    elif phase < 49:
        return "Waxing Crescent 🌒 - Growing energy"
    elif 49 <= phase <= 51:
        return "First Quarter 🌓 - Balanced mood"
    elif phase < 99:
        return "Waxing Gibbous 🌔 - Excited and intense"
    else:
        return "Full Moon 🌕 - High energy and emotions"

mood_text = moon_mood(phase)

# Step 3: Get moon image from NASA (SVS API)
# NASA Moon Phase Images: https://svs.gsfc.nasa.gov/4955
# This URL generates an image for a specific date
date_str = today.strftime("%Y-%m-%d")
nasa_url = f"https://svs.gsfc.nasa.gov/vis/a000000/a004900/a004955/frames/730x730_1x1_30p/moon.{today.strftime('%Y%m%d')}.png"

# If today's image isn't available, fallback to a default NASA moon image
try:
    response = requests.get(nasa_url)
    response.raise_for_status()
except:
    nasa_url = "https://svs.gsfc.nasa.gov/vis/a000000/a004900/a004955/frames/730x730_1x1_30p/moon.20240101.png"
    response = requests.get(nasa_url)

# Step 4: Display image with mood
img = Image.open(BytesIO(response.content))

plt.imshow(img)
plt.axis("off")
plt.title(f"Moon phase: {phase:.1f}%\n{mood_text}", fontsize=12)
plt.show()
336322....0
