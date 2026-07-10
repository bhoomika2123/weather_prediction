import customtkinter as ctk
from gui.styles import FONT_BODY, FONT_H2

class Sidebar(ctk.CTkFrame):
    def __init__(self, master, on_view_change, on_theme_toggle, colors):
        super().__init__(master, fg_color=colors["panel"], corner_radius=0, width=210)
        self.on_view_change = on_view_change
        self.on_theme_toggle = on_theme_toggle
        self.colors = colors
        self.grid_propagate(False)
        self._build()

    def _build(self):
        ctk.CTkLabel(self, text="Weather AI", font=("Segoe UI", 24, "bold"), text_color=self.colors["text"]).pack(
            padx=20, pady=(28, 6), anchor="w"
        )
    
        for label, key in [("Dashboard", "dashboard"), ("Charts", "charts"), ("Workflow", "workflow")]:
            ctk.CTkButton(
                self,
                text=label,
                height=44,
                corner_radius=8,
                font=FONT_H2,
                fg_color="transparent",
                hover_color=self.colors["card"],
                text_color=self.colors["text"],
                anchor="w",
                command=lambda view=key: self.on_view_change(view),
            ).pack(fill="x", padx=14, pady=5)

        ctk.CTkFrame(self, fg_color="transparent").pack(expand=True, fill="both")
        ctk.CTkButton(
            self,
            text="Dark / Light",
            height=40,
            corner_radius=8,
            fg_color=self.colors["accent_2"],
            command=self.on_theme_toggle,
        ).pack(fill="x", padx=16, pady=(0, 24))
