import requests
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime

# Google Sheets setup
scope = [ 'https://www.googleapis.com/auth/spreadsheets', 'https://www.googleapis.com/auth/drive' ]
creds = Credentials.from_service_account_file("service_account.json", scopes=scope)
client = gspread.authorize(creds)

sheet = client.open("weather logger").sheet1  # Use your actual sheet name

# Weather API call (London)
url = "https://api.open-meteo.com/v1/forecast?latitude=51.5072&longitude=-0.1276&current=temperature_2m,relative_humidity_2m"
response = requests.get(url)
data = response.json()

temperature = data["current"]["temperature_2m"]
humidity = data["current"]["relative_humidity_2m"]

# Append row
sheet.append_row([
    datetime.utcnow().isoformat(),
    "London",
    temperature,
    humidity
])

print("Weather added to Google Sheet.")
