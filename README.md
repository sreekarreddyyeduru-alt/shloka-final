# SHLOKA

Sanskrit shloka learning platform built with Flask.

## Run It

### Windows
Double-click `start.bat`

### Mac / Linux
```
bash start.sh
```

### Any OS
```
pip install -r requirements.txt
python run.py
```

Open browser at http://localhost:5000

## Demo Accounts

| Role    | Email              | Password |
|---------|--------------------|----------|
| Creator | admin@shloka.app   | admin123 |
| Learner | demo@shloka.app    | demo123  |

## Fix: "Exited with status 127"

This means Python is not installed or not in your PATH.

1. Download Python from https://www.python.org/downloads/
2. During install on Windows: check "Add Python to PATH"
3. After install, open a new terminal and run: python run.py
