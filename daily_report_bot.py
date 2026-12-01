import pyautogui
import pyperclip
import openpyxl
import os
import time

from datetime import datetime
from pathlib import Path
from openpyxl.styles import Font, Alignment


# Project settings
CITY = "Chennai"

BASE_DIR = Path(__file__).parent
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

now = datetime.now()
report_date = now.strftime("%Y-%m-%d")
report_time = now.strftime("%H:%M:%S")

report_file = REPORT_DIR / f"daily_weather_report_{report_date}.xlsx"

print("Starting Daily Weather Report Bot...")


# Step 1: Open Google Chrome
print("Opening Google Chrome...")

pyautogui.hotkey("win", "r")
time.sleep(2)

pyautogui.write("chrome", interval=0.1)
pyautogui.press("enter")

time.sleep(5)


# Step 2: Open weather website
print("Opening weather website...")

pyautogui.hotkey("ctrl", "l")

weather_url = (
    f"https://wttr.in/{CITY}?format=%t|%h|%w"
)

pyautogui.write(weather_url, interval=0.03)
pyautogui.press("enter")

time.sleep(8)


# Step 3: Copy weather information
print("Collecting weather information...")

pyautogui.hotkey("ctrl", "a")
pyautogui.hotkey("ctrl", "c")

time.sleep(2)

weather_data = pyperclip.paste().strip()

print("Weather data:", weather_data)


# Step 4: Extract weather details
weather_parts = weather_data.split("|")

if len(weather_parts) < 3:
    raise ValueError(
        "Unable to read weather information. "
        "Please check the weather website."
    )

temperature = weather_parts[0].strip()
humidity = weather_parts[1].strip()
wind = weather_parts[2].strip()


# Step 5: Create Excel report
print("Creating Excel report...")

workbook = openpyxl.Workbook()
sheet = workbook.active

sheet.title = "Daily Weather Report"

headers = [
    "Date and Time",
    "Temperature",
    "Humidity",
    "Wind",
    "Comment"
]

sheet.append(headers)

row_data = [
    f"{report_date} {report_time}",
    temperature,
    humidity,
    wind,
    "Daily weather status checked."
]

sheet.append(row_data)


# Step 6: Format Excel sheet
for cell in sheet[1]:
    cell.font = Font(bold=True)
    cell.alignment = Alignment(horizontal="center")

for column in sheet.columns:
    column_letter = column[0].column_letter
    sheet.column_dimensions[column_letter].width = 25

sheet.freeze_panes = "A2"

workbook.save(report_file)

print("Excel report saved:", report_file)


# Step 7: Open Excel report
print("Opening Excel report...")

os.startfile(str(report_file))

time.sleep(8)


# Step 8: Capture screenshot
print("Capturing screenshot...")

screenshot_file = (
    REPORT_DIR / f"weather_report_{report_date}.png"
)

pyautogui.screenshot().save(str(screenshot_file))

print("Screenshot saved:", screenshot_file)

print("\nDaily Weather Report Bot completed successfully!")