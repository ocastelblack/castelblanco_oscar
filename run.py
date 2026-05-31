import sys
import webbrowser
from pathlib import Path
from threading import Timer

# Agregar src al path
BASE_DIR = Path(__file__).resolve().parent
SRC_DIR = BASE_DIR / "src"

sys.path.insert(0, str(SRC_DIR))

from seed import seed_database
from app import app


def open_browser():
    webbrowser.open(
        "http://127.0.0.1:5000"
    )


if __name__ == "__main__":

    print("Initializing database...")

    seed_database()

    print("Starting application...")
    print("Opening dashboard...")

    Timer(
        1.5,
        open_browser
    ).start()

    app.run(debug=True, use_reloader=False)