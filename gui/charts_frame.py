from __future__ import annotations

import pandas as pd
import customtkinter as ctk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from gui.styles import FONT_H2


class ChartsFrame(ctk.CTkFrame):
    def __init__(self, master, colors, forecast):
        super().__init__(master, fg_color="transparent")
        self.colors = colors
        self.forecast = forecast
        self.canvas_widgets = []
        self._build()

    def _build(self):
        ctk.CTkLabel(
            self,
            text="Weather Analytics",
            font=FONT_H2,
            text_color=self.colors["text"],
        ).pack(anchor="w")

        self.chart_grid = ctk.CTkFrame(self, fg_color="transparent")
        self.chart_grid.pack(fill="both", expand=True, pady=(10, 0))

        self.render_charts()

    def _add_chart(self, fig, row, column):
        frame = ctk.CTkFrame(
            self.chart_grid,
            fg_color=self.colors["card"],
            corner_radius=12
        )
        frame.grid(row=row, column=column, sticky="nsew", padx=6, pady=6)

        self.chart_grid.grid_rowconfigure(row, weight=1)
        self.chart_grid.grid_columnconfigure(column, weight=1)

        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=8, pady=8)

    def render_charts(self):
        try:
            df = pd.DataFrame(self.forecast["hourly"])
        except Exception:
            ctk.CTkLabel(
                self.chart_grid,
                text="Weather data unavailable.",
                text_color=self.colors["text"],
            ).pack()
            return

        chart_specs = [
            ("Temperature Trend", "temperature", "#ef4444"),
            ("Humidity Trend", "humidity", "#2563eb"),
            ("Wind Speed Trend", "wind_speed", "#14b8a6"),
            ("Rainfall Prediction", "rain", "#64748b"),
        ]

        for i, (title, column, color) in enumerate(chart_specs):
            fig = Figure(figsize=(4.5, 2.5), dpi=90)
            ax = fig.add_subplot(111)

            ax.plot(df["time"], df[column], marker="o", color=color)
            ax.fill_between(range(len(df)), df[column], alpha=0.2, color=color)

            ax.set_title(title, fontsize=10)
            ax.tick_params(axis="x", rotation=30, labelsize=8)
            ax.tick_params(axis="y", labelsize=8)
            ax.grid(True, alpha=0.3)

            fig.tight_layout()

            self._add_chart(fig, i // 2, i % 2)