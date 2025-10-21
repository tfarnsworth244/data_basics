"""
Configuration settings for Pinterest Recipe Recommender
"""
import os
from pathlib import Path

BASE_DIR = Path(__file__).parent

PINTEREST_API_KEY = os.getenv('PINTEREST_API_KEY', '')
PINTEREST_API_SECRET = os.getenv('PINTEREST_API_SECRET', '')
PINTEREST_ACCESS_TOKEN = os.getenv('PINTEREST_ACCESS_TOKEN', '')

USER_PROFILE_PATH = BASE_DIR / 'user_profile.json'
CACHE_DIR = BASE_DIR / 'cache'
CACHE_DIR.mkdir(exist_ok=True)

RECIPE_CATEGORIES = [
    'Italian',
    'Mexican',
    'Asian',
    'American',
    'Mediterranean',
    'Indian',
    'Thai',
    'French',
    'Greek',
    'Vegetarian',
    'Vegan',
    'Low-carb',
    'Keto',
    'Paleo'
]

MEAL_TYPES = ['Quick & Easy', 'Comfort Food', 'Healthy', 'Gourmet', 'Budget-friendly']

DEFAULT_RECOMMENDATIONS_PER_WEEK = 7
