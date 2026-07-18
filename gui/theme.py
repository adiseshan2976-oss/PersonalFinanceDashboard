current_theme = "light"



LIGHT = {

    "BACKGROUND": "#f1f5f9",

    "CARD": "#ffffff",

    "PRIMARY": "#2563eb",

    "SUCCESS": "#16a34a",

    "DANGER": "#dc2626",

    "PURPLE": "#9333ea",

    "TEXT": "#1e293b",

    "SECONDARY_TEXT": "#64748b",

    "SIDEBAR": "#1e293b",

    "SIDEBAR_HOVER": "#475569"

}



DARK = {

    "BACKGROUND": "#0f172a",

    "CARD": "#1e293b",

    "PRIMARY": "#3b82f6",

    "SUCCESS": "#22c55e",

    "DANGER": "#ef4444",

    "PURPLE": "#a855f7",

    "TEXT": "#f8fafc",

    "SECONDARY_TEXT": "#cbd5e1",

    "SIDEBAR": "#020617",

    "SIDEBAR_HOVER": "#334155"

}



def get_theme():

    if current_theme == "dark":

        return DARK

    return LIGHT



def toggle_theme():

    global current_theme


    if current_theme == "light":

        current_theme = "dark"

    else:

        current_theme = "light"