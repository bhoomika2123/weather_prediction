# AI-Based Weather Prediction System

An MCA final year Python project for live weather monitoring, AI-based weather prediction, hourly forecasts, weekly forecasts, and visual analytics.

## Features

- Live weather search for any city using OpenWeatherMap API
- Current temperature, humidity, wind speed, pressure, visibility, coordinates, sunrise, and sunset
- Next 24-hour forecast
- 7-day forecast summary
- Machine learning models for temperature, humidity, wind speed, rain probability, and weather condition classification
- Modern CustomTkinter dashboard with dark and light mode
- Matplotlib analytics charts embedded in the GUI
- Offline demo mode when API access is unavailable

## Installation

```bash
cd weather_prediction_system
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## API Setup

1. Create an account at https://openweathermap.org/api
2. Generate an API key
3. Set the key before running the app:

```bash
set OPENWEATHER_API_KEY=your_api_key_here
```

## Train Models

```bash
python models/train_model.py
```

## Run Application

```bash
python main.py
```

## Project Structure

```text
weather_prediction_system/
├── main.py
├── requirements.txt
├── README.md
├── data/weather_dataset.csv
├── models/train_model.py
├── models/temperature_model.pkl
├── models/humidity_model.pkl
├── models/wind_model.pkl
├── models/rain_model.pkl
├── api/weather_api.py
├── api/config.py
├── gui/dashboard.py
├── gui/forecast_frame.py
├── gui/charts_frame.py
├── gui/sidebar.py
├── gui/styles.py
├── assets/logo.png
├── utils/preprocess.py
├── utils/predictor.py
├── utils/helper.py
└── reports/MCA_Project_Report.docx
```

## Screenshots

Add dashboard screenshots in this section after running the application.

## Error Handling

The application handles invalid cities, missing internet, API failures, empty searches, missing datasets, and missing models with user-friendly messages.
