# 🌦️ Daily Weather Report Automation Bot

A Python-based desktop automation project that collects weather information and automatically generates daily Excel weather reports.

## 📌 Project Overview

The Daily Weather Report Automation Bot automates the process of collecting weather information from a web browser and creating structured Excel reports.

It uses PyAutoGUI to automate browser interactions, Pyperclip to retrieve weather information, and OpenPyXL to generate and format Excel reports.

## ✨ Features

- Automatically launches Google Chrome.
- Opens the wttr.in weather service.
- Collects temperature, humidity, and wind speed.
- Copies weather information using Pyperclip.
- Generates formatted Excel reports.
- Saves reports in a dedicated folder.
- Automatically opens the generated Excel report.
- Captures screenshots for documentation.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyAutoGUI | Desktop automation |
| Pyperclip | Clipboard operations |
| OpenPyXL | Excel report generation |
| Google Chrome | Weather information access |
| Microsoft Excel | Viewing generated reports |

## 📂 Project Structure

```text
daily-report-bot/
│
├── venv/
│
├── daily_report_bot.py
│
├── reports/
│   ├── daily_weather_report_YYYY-MM-DD.xlsx
│   └── weather_report_YYYY-MM-DD.png
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the Project Folder

```bash
cd daily-report-bot
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Required Packages

```bash
pip install pyautogui pyperclip openpyxl
```

## ▶️ How to Run

Execute the following command:

```bash
python daily_report_bot.py
```

The application will automatically:

1. Launch Google Chrome.
2. Access the weather service.
3. Collect weather information.
4. Generate an Excel report.
5. Save the report in the reports folder.
6. Open the Excel report.
7. Capture a screenshot.

## 📊 Sample Output

The generated Excel report contains:

| Field | Description |
|---|---|
| Date and Time | Report generation date and time |
| Temperature | Current temperature |
| Humidity | Current humidity |
| Wind | Current wind speed |
| Comment | Weather status comment |

## 📁 Output Files

All generated files are stored in the `reports/` directory.

- `daily_weather_report_YYYY-MM-DD.xlsx` – Generated Excel report.
- `weather_report_YYYY-MM-DD.png` – Screenshot of the report.

## 🚀 Future Enhancements

- Support for multiple cities.
- Automatic daily report scheduling.
- Historical weather data tracking.
- Improved error handling.
- Automated email delivery of reports.
- Enhanced Excel formatting and visualizations.

## 🎯 Learning Outcomes

This project demonstrates practical implementation of:

- Python programming.
- Desktop automation.
- Browser interaction.
- Clipboard handling.
- Excel automation.
- File and folder management.
- Automated report generation.

## 👨‍💻 Author

**Imran**

GitHub: [Add your GitHub profile link here]

---

⭐ If you find this project useful, feel free to explore and improve it!
