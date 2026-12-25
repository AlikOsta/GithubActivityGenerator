import os
from dotenv import load_dotenv

load_dotenv()

def get_config() -> dict:

    data = {
        "repo_link": os.getenv("REPO_LINK"),
        "days": os.getenv("DAYS"),
        "min_commits": os.getenv("MIN_COMMITS"),
        "max_commits": os.getenv("MAX_COMMITS"),
        "variability": os.getenv("VARIABLITY"),
        "with_weekends": os.getenv("WITH_WEEKENDS")
    }

    return data