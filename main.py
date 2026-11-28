from ui import render_card
# It will say both things change in "speak": f"{status}. {subtitle}" in ui.py
def run():
    return render_card(
        status="Hello World!", # Title
        subtitle="Test Plugin" # Subtitle
    )