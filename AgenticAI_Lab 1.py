import pytz
from datetime import datetime
import ipywidgets as widgets
from IPython.display import display

# Time zones
IST = pytz.timezone("Asia/Kolkata")
US = pytz.timezone("America/New_York")
UK = pytz.timezone("Europe/London")
AUS = pytz.timezone("Australia/Sydney")
JAPAN = pytz.timezone("Asia/Tokyo")

input_box = widgets.Text(
    placeholder='YYYY-MM-DD HH:MM',
    description='IST Time:',
)

button = widgets.Button(description="Convert Time")
output = widgets.Output()

def convert(b):
    with output:
        output.clear_output()
        try:
            ist_time = datetime.strptime(input_box.value, "%Y-%m-%d %H:%M")
            ist_time = IST.localize(ist_time)

            print("🌍 Converted Times:\n")
            print("🇮🇳 IST      :", ist_time.strftime("%Y-%m-%d %H:%M"))
            print("🇺🇸 US       :", ist_time.astimezone(US).strftime("%Y-%m-%d %H:%M"))
            print("🇬🇧 UK       :", ist_time.astimezone(UK).strftime("%Y-%m-%d %H:%M"))
            print("🇦🇺 Australia:", ist_time.astimezone(AUS).strftime("%Y-%m-%d %H:%M"))
            print("🇯🇵 Japan    :", ist_time.astimezone(JAPAN).strftime("%Y-%m-%d %H:%M"))
        except:
            print("❌ Invalid format! Example: 2026-04-06 14:30")

button.on_click(convert)

display(input_box, button, output)