from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
DEFAULT_DB_PATH = DATA_DIR / "weather.db"
DEFAULT_CLOUD_PATH = DATA_DIR / "weather_cloud.json"

