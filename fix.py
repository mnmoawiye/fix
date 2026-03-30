import os
import random
from datetime import datetime

# ============================================================
# Exercise 1 -- datetime dependency
# ============================================================

def get_store_status(hour=None):
    if hour is None:
        hour = datetime.now().hour
    if 9 <= hour < 21:
        return "Store is open"
    else:
        return "Store is closed"

def test_store_open():
    assert get_store_status(hour=10) == "Store is open"

def test_store_closed():
    assert get_store_status(hour=22) == "Store is closed"


# ============================================================
# Exercise 2 -- random dependency
# ============================================================

def assign_study_group():
    return random.choice(["Group A", "Group B", "Group C"])


def test_assign_study_group():
    pass  # replace with your test


# ============================================================
# Exercise 3 -- environment variable dependency
# ============================================================

def get_api_url(env=None):
    if env is None:
        env = os.getenv("APP_ENV")
    if env == "production":
        return "https://api.example.com"
    else:
        return "https://staging.example.com"

def test_api_url_production():
    assert get_api_url(env="production") == "https://api.example.com"

def test_api_url_staging():
    assert get_api_url(env="staging") == "https://staging.example.com"