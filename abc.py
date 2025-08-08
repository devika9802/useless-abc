import ephem
from datetime import datetime

# Step 1: Get the current date and time
now = datetime.utcnow()

# Step 2: Create an ephem Date object from current time
date = ephem.Date(now)

# Step 3: Create a Moon object
moon = ephem.Moon(date)

# Step 4: Calculate the moon phase as a float between 0 and 1
# 0 means New Moon, 0.5 means Full Moon
moon_phase = moon.phase / 100  # ephem.moon.phase returns percentage (0-100)

# Step 5: Define function to get moon phase "mood" name
def get_moon_phase_name(phase):
    if phase == 0:
        return "New Moon"
    elif 0 < phase < 0.25:
        return "Waxing Crescent"
    elif phase == 0.25:
        return "First Quarter"
    elif 0.25 < phase < 0.5:
        return "Waxing Gibbous"
    elif phase == 0.5:
        return "Full Moon"
    elif 0.5 < phase < 0.75:
        return "Waning Gibbous"
    elif phase == 0.75:
        return "Last Quarter"
    elif 0.75 < phase < 1:
        return "Waning Crescent"
    else:
        return "New Moon"

# Step 6: Print moon phase and mood
moon_mood = get_moon_phase_name(moon_phase)
print(f"Date (UTC): {now.strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Moon phase (0=new, 1=new, 0.5=full): {moon_phase:.2f}")
print(f"Moon mood (phase name): {moon_mood}")