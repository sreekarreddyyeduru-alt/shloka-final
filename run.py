"""
SHLOKA — run.py
====================
Run:   python run.py
Then open:  http://localhost:5000
"""
import sys
import socket

# ── Python version check ──────────────────────────────────────────────────────
if sys.version_info < (3, 8):
    print("ERROR: Python 3.8 or newer is required.")
    print(f"You have: Python {sys.version}")
    print("Download: https://www.python.org/downloads/")
    sys.exit(1)

# ── Dependency check ──────────────────────────────────────────────────────────
REQUIRED = {
    "flask":             "Flask",
    "flask_sqlalchemy":  "Flask-SQLAlchemy",
    "flask_login":       "Flask-Login",
    "slugify":           "python-slugify",
}
missing = []
for mod, pkg in REQUIRED.items():
    try:
        __import__(mod)
    except ImportError:
        missing.append(pkg)

if missing:
    print("\nERROR: Missing packages. Run this command first:\n")
    print(f"    pip install {' '.join(missing)}\n")
    print("Or install everything at once:\n")
    print("    pip install -r requirements.txt\n")
    sys.exit(1)

# ── Find a free port ──────────────────────────────────────────────────────────
def free_port(start=5000, end=5020):
    for p in range(start, end):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                s.bind(("", p))
                return p
            except OSError:
                continue
    return start

# ── Start ─────────────────────────────────────────────────────────────────────
from app import create_app

application = create_app()

if __name__ == "__main__":
    port = free_port()
    print()
    print("=" * 52)
    print("  SHLOKA  —  Ancient words. Timeless practice.")
    print("=" * 52)
    print(f"  Open in browser:  http://localhost:{port}")
    print()
    print("  Demo accounts:")
    print("  Creator  ->  admin@shloka.app  /  admin123")
    print("  Learner  ->  demo@shloka.app   /  demo123")
    print("=" * 52)
    print("  Press CTRL+C to stop")
    print()
    application.run(host="0.0.0.0", port=port, debug=False, use_reloader=False)
