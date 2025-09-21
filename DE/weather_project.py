import requests
import psycopg2
from datetime import datetime
import matplotlib.pyplot as plt

# 🔑 Replace this with your actual OpenWeather API key
API_KEY = "c1388c1ee21ea0bfb266ebd925dc3d4c"
CITY = "Mumbai"

# 🌐 OpenWeather API endpoint
url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

# 📡 Fetch data
res = requests.get(url).json()
print("API Response:", res)  # Debug: see what you got

if "main" not in res:
    print("❌ Error fetching weather data:", res.get("message", "Unknown error"))
    exit()

# ✅ Extract weather info
temperature = res['main']['temp']
humidity = res['main']['humidity']
description = res['weather'][0]['description']
obs_time = datetime.fromtimestamp(res['dt'])

print(f"Weather in {CITY}: {temperature}°C, {humidity}%, {description} at {obs_time}")

# 🗄️ Connect to PostgreSQL
try:
    conn = psycopg2.connect(
        dbname="weatherdb",
        user="weatheruser",
        password="newpassword123",   # 👈 use the password you set in pgAdmin
        host="localhost",
        port="5432"
    )
    cur = conn.cursor()

    # Insert data
    cur.execute("""
        INSERT INTO weather_data (city, temperature, humidity, description, obs_time)
        VALUES (%s, %s, %s, %s, %s)
    """, (CITY, temperature, humidity, description, obs_time))

    conn.commit()
    print("✅ Weather data inserted into PostgreSQL successfully!")

    # 📊 Fetch last 10 records for plotting
    cur.execute("""
        SELECT obs_time, temperature, humidity
        FROM weather_data
        ORDER BY obs_time DESC
        LIMIT 10;
    """)
    rows = cur.fetchall()

    cur.close()
    conn.close()

    # Prepare data for plotting
    times = [row[0] for row in rows][::-1]   # reverse for oldest → newest
    temps = [row[1] for row in rows][::-1]
    hums  = [row[2] for row in rows][::-1]

    # Plot
    plt.figure(figsize=(10,5))
    plt.plot(times, temps, marker="o", label="Temperature (°C)")
    plt.plot(times, hums, marker="s", label="Humidity (%)")

    plt.title(f"Weather Trends in {CITY}")
    plt.xlabel("Observation Time")
    plt.ylabel("Values")
    plt.legend()
    plt.grid(True)
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.show()

except Exception as e:
    print("❌ Database error:", e)
