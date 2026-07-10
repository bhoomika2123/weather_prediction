from __future__ import annotations

from tkinter import messagebox

import customtkinter as ctk

from api.config import DEFAULT_CITY
from api.weather_api import OpenWeatherClient, WeatherAPIError
from gui.charts_frame import ChartsFrame
from gui.forecast_frame import ForecastFrame
from gui.sidebar import Sidebar
from gui.styles import FONT_BODY, FONT_H1, FONT_H2, FONT_TITLE, theme_colors
from utils.helper import celsius, condition_emoji, current_date_time, meters_to_km, percent
from utils.predictor import ModelMissingError, WeatherPredictor
from utils.preprocess import live_snapshot_to_features

class WeatherDashboard(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("AI-Based Weather Prediction System")
        self.geometry("1260x780")
        self.minsize(1040, 680)
        self.mode = "dark"
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        self.colors = theme_colors(self.mode)
        self.api = OpenWeatherClient()
        self.predictor = None
        self.current_city=DEFAULT_CITY
        try:
            self.predictor = WeatherPredictor()
        except ModelMissingError:
            self.predictor = None
        self.current_view = "dashboard"
        self._build_shell()
        self.load_city(DEFAULT_CITY)

    def _build_shell(self):
        self.configure(fg_color=self.colors["bg"])
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.sidebar = Sidebar(self, self.show_view, self.toggle_theme, self.colors)
        self.sidebar.grid(row=0, column=0, sticky="ns")
        self.content = ctk.CTkFrame(self, fg_color="transparent")
        self.content.grid(row=0, column=1, sticky="nsew", padx=24, pady=20)
        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(2, weight=1)
        self._build_topbar()
        self.view_container = ctk.CTkScrollableFrame(self.content, fg_color="transparent")
        self.view_container.grid(row=2, column=0, sticky="nsew", pady=(16, 0))
        self.build_dashboard_view()
        
    def _build_topbar(self):
        topbar = ctk.CTkFrame(self.content, fg_color="transparent")
        topbar.grid(row=0, column=0, sticky="ew")
        topbar.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(topbar, text="AI-Based Weather Prediction System", font=FONT_TITLE, text_color=self.colors["text"]).grid(
            row=0, column=0, sticky="w"
        )
        search = ctk.CTkFrame(self.content, fg_color=self.colors["card"], corner_radius=14)
        search.grid(row=1, column=0, sticky="ew", pady=(18, 0))
        search.grid_columnconfigure(0, weight=1)
        self.search_entry = ctk.CTkEntry(search, placeholder_text="Search city", height=44, border_width=0, font=FONT_BODY)
        self.search_entry.grid(row=0, column=0, sticky="ew", padx=(14, 8), pady=10)
        self.search_entry.bind("<Return>", lambda _event: self.load_city(self.search_entry.get()))
        ctk.CTkButton(
            search,
            text="Search",
            height=44,
            corner_radius=10,
            fg_color=self.colors["accent_2"],
            command=lambda: self.load_city(self.search_entry.get()),
        ).grid(row=0, column=1, padx=(0, 10), pady=10)

    def clear_view(self):
        for child in self.view_container.winfo_children():
            child.destroy()

    def show_view(self, view: str):
        self.current_view = view
        if view == "dashboard":
            self.build_dashboard_view()
        elif view == "charts":
            self.build_charts_view()
        else:
            self.build_workflow_view()

    def build_dashboard_view(self):
        self.clear_view()
        self.summary_grid = ctk.CTkFrame(self.view_container, fg_color="transparent")
        self.summary_grid.pack(fill="x")
        self.forecast_frame = ForecastFrame(self.view_container, self.colors)
        self.forecast_frame.pack(fill="both", expand=True, pady=(18, 0))

    def build_charts_view(self):
        self.clear_view()
        forecast = self.api.get_forecast(self.current_city)
        ChartsFrame(self.view_container, self.colors, forecast).pack(fill="both", expand=True)
        ChartsFrame(self.view_container, self.colors).pack(fill="both", expand=True)

    def build_workflow_view(self):
        self.clear_view()
        ctk.CTkLabel(self.view_container, text="Project Workflow", font=FONT_H1, text_color=self.colors["text"]).pack(anchor="w")
        steps = ["Data Collection", "Data Preprocessing", "Machine Learning Training", "Prediction", "Visualization", "Weather Dashboard"]
        for index, step in enumerate(steps):
            card = ctk.CTkFrame(self.view_container, fg_color=self.colors["card"], corner_radius=12)
            card.pack(fill="x", pady=6)
            ctk.CTkLabel(card, text=f"{index + 1}. {step}", font=FONT_H2, text_color=self.colors["text"]).pack(anchor="w", padx=18, pady=14)
            if index < len(steps) - 1:
                ctk.CTkLabel(self.view_container, text="↓", font=("Segoe UI", 20, "bold"), text_color=self.colors["accent"]).pack()

    def toggle_theme(self):
        self.mode = "light" if self.mode == "dark" else "dark"
        ctk.set_appearance_mode(self.mode)
        self.colors = theme_colors(self.mode)
        self.sidebar.destroy()
        self.content.destroy()
        self._build_shell()
        self.load_city(self.current_city)

    def _demo_snapshot(self, city: str):
        from types import SimpleNamespace

        date, time = current_date_time()
        return SimpleNamespace(
            city=city.title() or DEFAULT_CITY,
            country="Demo",
            temperature=28.4,
            humidity=72,
            wind_speed=3.8,
            pressure=1012,
            visibility=8000,
            condition="Clouds",
            icon="03d",
            latitude=12.9141,
            longitude=74.8560,
            sunrise="06:01 AM",
            sunset="06:48 PM",
            date=date,
            time=time,
        )

    def _demo_forecast(self):
        return {
            "hourly": [
                {"time": f"{h:02d}:00", "temperature": 25 + (h % 5), "humidity": 65 + h, "condition": "Clouds"}
                for h in range(0, 24, 3)
            ],
            "daily": [
                {"day": day, "min_temperature": 23 + i, "max_temperature": 30 + i, "humidity": 68 + i, "condition": "Clouds"}
                for i, day in enumerate(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
            ],
        }
    def load_city(self, city: str):
        city = city.strip()

        if not city:
            messagebox.showwarning("Empty Search", "Please enter a city name.")
            return

        try:
            snapshot = self.api.get_current_weather(city)
            forecast = self.api.get_forecast(city)

            self.current_city = city
            self.current_forecast = forecast

        except WeatherAPIError as exc:
            messagebox.showinfo(
                "Weather Data",
                f"{exc}\n\nShowing offline demo weather."
            )

            snapshot = self._demo_snapshot(city)
            forecast = self._demo_forecast()

            self.current_city = city
            self.current_forecast = forecast

        if self.current_view == "charts":
            self.build_charts_view()
        else:
            self.render_weather(snapshot, forecast)

    def render_weather(self, snapshot, forecast):
        if self.current_view != "dashboard":
            self.build_dashboard_view()
        for child in self.summary_grid.winfo_children():
            child.destroy()

        self.summary_grid.grid_columnconfigure((0, 1, 2, 3), weight=1)
        location = f"{snapshot.city}, {snapshot.country}".rstrip(", ")
        main = ctk.CTkFrame(self.summary_grid, fg_color=self.colors["card"], corner_radius=18)
        main.grid(row=0, column=0, columnspan=2, sticky="nsew", padx=(0, 8), pady=6)
        ctk.CTkLabel(main, text=location, font=FONT_H1, text_color=self.colors["text"]).pack(anchor="w", padx=22, pady=(20, 4))
        ctk.CTkLabel(main, text=f"{condition_emoji(snapshot.condition)} {celsius(snapshot.temperature)}", font=("Segoe UI", 46, "bold"), text_color=self.colors["text"]).pack(anchor="w", padx=22)
        ctk.CTkLabel(main, text=snapshot.condition, font=FONT_H2, text_color=self.colors["muted"]).pack(anchor="w", padx=22)
        ctk.CTkLabel(main, text=f"{snapshot.date}  |  {snapshot.time}", font=FONT_BODY, text_color=self.colors["muted"]).pack(anchor="w", padx=22, pady=(8, 18))

        prediction_text = "Run training to enable AI predictions."
        if self.predictor:
            try:
                predicted = self.predictor.predict(live_snapshot_to_features(snapshot))
                prediction_text = (
                    f"AI: {celsius(predicted['temperature'])}, "
                    f"Rain {percent(predicted['rain_probability'])}, {predicted['weather_condition']}"
                )
            except Exception:
                prediction_text = "AI prediction unavailable."
        ctk.CTkLabel(main, text=prediction_text, font=FONT_BODY, text_color=self.colors["accent"]).pack(anchor="w", padx=22, pady=(0, 18))

        metrics = [
            ("Humidity", f"{snapshot.humidity}%"),
            ("Wind Speed", f"{snapshot.wind_speed:.1f} m/s"),
            ("Visibility", meters_to_km(snapshot.visibility)),
            ("Sunrise", snapshot.sunrise),
            ("Sunset", snapshot.sunset),
            ("Condition", snapshot.condition),
        ]
        for index, (label, value) in enumerate(metrics):
            card = ctk.CTkFrame(self.summary_grid, fg_color=self.colors["card"], corner_radius=14)
            card.grid(row=0 + index // 2, column=2 + index % 2, sticky="nsew", padx=6, pady=6)
            ctk.CTkLabel(card, text=label, font=FONT_BODY, text_color=self.colors["muted"]).pack(anchor="w", padx=16, pady=(14, 3))
            ctk.CTkLabel(card, text=value, font=FONT_H2, text_color=self.colors["text"]).pack(anchor="w", padx=16, pady=(0, 14))
        self.forecast_frame.update_forecast(forecast)