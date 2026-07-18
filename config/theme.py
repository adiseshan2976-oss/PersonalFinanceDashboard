current_theme = "light"



THEMES = {

    "light": {

        "BACKGROUND": "#f1f5f9",
        "CARD": "#ffffff",
        "TEXT": "#111827",
        "SIDEBAR": "#1e293b",

        "BUTTON": "#2563eb",
        "SUCCESS": "#16a34a",
        "WARNING": "#f59e0b",
        "DANGER": "#dc2626",

        "ENTRY": "#ffffff",
        "BORDER": "#cbd5e1"

    },


    "dark": {

        "BACKGROUND": "#111827",
        "CARD": "#1f2937",
        "TEXT": "#f9fafb",
        "SIDEBAR": "#020617",

        "BUTTON": "#3b82f6",
        "SUCCESS": "#22c55e",
        "WARNING": "#fbbf24",
        "DANGER": "#ef4444",

        "ENTRY": "#374151",
        "BORDER": "#4b5563"

    }

}



def get_theme():

    return THEMES[current_theme]



def set_theme(name):

    global current_theme


    if name in THEMES:

        current_theme = name