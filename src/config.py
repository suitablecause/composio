import os
from dotenv import load_dotenv

print("Loading env...")

load_dotenv()

def getEnvVariable(key: str):
    value = os.environ.get(key)
    if value is None:
        raise ValueError(f"Missing required env var: {key}")
    return value