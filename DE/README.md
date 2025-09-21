# Weather Capstone Project

This repository contains code and supporting files for the Capstone project:
Fetch live weather data from a public API, store in PostgreSQL, visualize 30-day data for a city, and run basic ML forecasts.

## Files
- `create_db.sql` - SQL to create database and table.
- `fetch_and_store.py` - Fetch current/historical weather from WeatherAPI and store to PostgreSQL.
- `visualize.py` - Generate visualization for last 30 days for one city.
- `forecast.py` - Train a simple Linear Regression model to forecast next-day temperature.
- `requirements.txt` - Python dependencies.
- `report_template.md` - Template for final PDF report (fill, then convert to PDF).
- `.gitignore` - Ignore env and DB credentials.
- `LICENSE` - MIT license.

## Quick setup
1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Create DB: run `create_db.sql` in psql or a DB client.
3. Set env vars:
   - `WEATHER_API_KEY` (from WeatherAPI or OpenWeatherMap)
   - `DATABASE_URL` (e.g. postgresql+psycopg2://postgres:password@localhost:5432/weather_capstone)
4. Run `python fetch_and_store.py` to fetch and save current weather.
5. Run `python visualize.py` to produce `weather_visualization.png`.
6. Run `python forecast.py` to train and produce forecast and model file `weather_model.pkl`.

Make sure PostgreSQL server is running and accessible.
