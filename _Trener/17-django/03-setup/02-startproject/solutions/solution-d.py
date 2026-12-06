from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR / 'myproject'
sys.path.append(str(PROJECT_DIR))