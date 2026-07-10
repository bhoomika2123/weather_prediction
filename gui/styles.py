COLORS = {
    "dark_bg": "#07111f",
    "light_bg": "#eaf4ff",
    "panel_dark": "#10243a",
    "panel_light": "#ffffff",
    "glass_dark": "#16324f",
    "glass_light": "#f7fbff",
    "accent": "#38bdf8",
    "accent_2": "#2563eb",
    "text_dark": "#f8fafc",
    "text_light": "#0f172a",
    "muted_dark": "#b6c7db",
    "muted_light": "#526579",
    "success": "#22c55e",
    "warning": "#f59e0b",
    "danger": "#ef4444",
}

FONT_TITLE = ("Segoe UI", 30, "bold")
FONT_H1 = ("Segoe UI", 22, "bold")
FONT_H2 = ("Segoe UI", 16, "bold")
FONT_BODY = ("Segoe UI", 13)
FONT_SMALL = ("Segoe UI", 11)


def theme_colors(mode: str) -> dict[str, str]:
    dark = mode == "dark"
    return {
        "bg": COLORS["dark_bg"] if dark else COLORS["light_bg"],
        "panel": COLORS["panel_dark"] if dark else COLORS["panel_light"],
        "card": COLORS["glass_dark"] if dark else COLORS["glass_light"],
        "text": COLORS["text_dark"] if dark else COLORS["text_light"],
        "muted": COLORS["muted_dark"] if dark else COLORS["muted_light"],
        "accent": COLORS["accent"],
        "accent_2": COLORS["accent_2"],
    }
