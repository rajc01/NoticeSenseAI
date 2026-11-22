import os
import json
import secrets
from datetime import datetime

KEYS_FILE = "api_keys.json"
ANALYTICS_FILE = "api_usage_analytics.json"


def load_api_keys():
    """
    Load API keys from api_keys.json.
    """
    if not os.path.exists(KEYS_FILE):
        save_api_keys({})
        return {}
    try:
        with open(KEYS_FILE, "r") as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading API keys: {e}")
        return {}


def save_api_keys(keys):
    """
    Save API keys to api_keys.json.
    """
    try:
        with open(KEYS_FILE, "w") as f:
            json.dump(keys, f, indent=4)
    except Exception as e:
        print(f"Error saving API keys: {e}")


def generate_api_key(label):
    """
    Generate a new API key and register it in api_keys.json.
    """
    keys = load_api_keys()
    
    new_key = f"NSAI_{secrets.token_hex(16)}"
    
    keys[new_key] = {
        "label": label,
        "created_at": datetime.now().isoformat(),
        "status": "active"
    }
    
    save_api_keys(keys)
    return new_key


def revoke_api_key(key):
    """
    Remove/revoke an API key from the registered keys.
    """
    keys = load_api_keys()
    if key in keys:
        del keys[key]
        save_api_keys(keys)
        return True
    return False


def validate_api_key(key):
    """
    Check if an API key is registered and active.
    """
    keys = load_api_keys()
    if key in keys:
        return keys[key].get("status") == "active"
    return False


def load_analytics():
    """
    Load request analytics logs.
    """
    if not os.path.exists(ANALYTICS_FILE):
        save_analytics([])
        return []
    try:
        with open(ANALYTICS_FILE, "r") as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading analytics: {e}")
        return []


def save_analytics(logs):
    """
    Save analytics logs.
    """
    try:
        with open(ANALYTICS_FILE, "w") as f:
            json.dump(logs, f, indent=4)
    except Exception as e:
        print(f"Error saving analytics: {e}")


def log_api_request(key, endpoint, method, status_code):
    """
    Append an API request entry to the analytics log.
    """
    logs = load_analytics()
    
    redacted_key = "N/A"
    if key and key.startswith("NSAI_"):
        redacted_key = f"{key[:9]}..."
        
    entry = {
        "timestamp": datetime.now().isoformat(),
        "api_key": redacted_key,
        "endpoint": endpoint,
        "method": method,
        "status_code": status_code
    }
    
    logs.append(entry)
    save_analytics(logs)
