import customtkinter as ctk

from gui.styles import FONT_BODY, FONT_H2, FONT_SMALL
from utils.helper import celsius, condition_emoji


class ForecastFrame(ctk.CTkFrame):
    def __init__(self, master, colors):
        super().__init__(master, fg_color="transparent")
        self.colors = colors
        self.hourly_container = None
        self.daily_container = None
        self._build()

    def _build(self):
        ctk.CTkLabel(self, text="Next 24 Hours", font=FONT_H2, text_color=self.colors["text"]).pack(anchor="w")
        self.hourly_container = ctk.CTkFrame(self, fg_color="transparent")
        self.hourly_container.pack(fill="x", pady=(8, 18))
        ctk.CTkLabel(self, text="7-Day Forecast", font=FONT_H2, text_color=self.colors["text"]).pack(anchor="w")
        self.daily_container = ctk.CTkFrame(self, fg_color="transparent")
        self.daily_container.pack(fill="x", pady=(8, 0))

    def update_forecast(self, forecast):
        print("Forecast data:",forecast)
        for container in [self.hourly_container, self.daily_container]:
            for child in container.winfo_children():
                child.destroy()
        for index, item in enumerate(forecast.get("hourly", [])):
            card = ctk.CTkFrame(self.hourly_container, fg_color=self.colors["card"], corner_radius=12)
            card.grid(row=0, column=index, sticky="nsew", padx=4)
            self.hourly_container.grid_columnconfigure(index, weight=1)
            ctk.CTkLabel(card, text=item["time"], font=FONT_SMALL, text_color=self.colors["muted"]).pack(pady=(10, 2))
            ctk.CTkLabel(card, text=condition_emoji(item["condition"]), font=("Segoe UI", 22), text_color=self.colors["text"]).pack()
            ctk.CTkLabel(card, text=celsius(item["temperature"]), font=FONT_BODY, text_color=self.colors["text"]).pack()
            ctk.CTkLabel(card, text=f"{item['humidity']}%", font=FONT_SMALL, text_color=self.colors["muted"]).pack(pady=(0, 10))

        for index, item in enumerate(forecast.get("daily", [])):
            row = ctk.CTkFrame(self.daily_container, fg_color=self.colors["card"], corner_radius=10)
            row.pack(fill="x", pady=4)
            values = [
                item["day"],
                f"{item['min_temperature']:.1f}° / {item['max_temperature']:.1f}°",
                f"{item['humidity']}%",
                item["condition"],
            ]
            for col, value in enumerate(values):
                ctk.CTkLabel(row, text=value, font=FONT_BODY, text_color=self.colors["text"], anchor="w").grid(
                    row=0, column=col, sticky="ew", padx=14, pady=10
                )
                row.grid_columnconfigure(col, weight=1)
