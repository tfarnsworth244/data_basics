"""
User profile management for recipe preferences
"""
import json
from typing import List, Dict, Optional
from pathlib import Path
from config import USER_PROFILE_PATH, RECIPE_CATEGORIES


class UserProfile:
    """Manages user preferences and recipe history"""

    def __init__(self, profile_path: Path = USER_PROFILE_PATH):
        self.profile_path = profile_path
        self.profile = self._load_profile()

    def _load_profile(self) -> Dict:
        """Load user profile from file or create default"""
        if self.profile_path.exists():
            with open(self.profile_path, 'r') as f:
                return json.load(f)
        return self._create_default_profile()

    def _create_default_profile(self) -> Dict:
        """Create default user profile"""
        return {
            'favorite_cuisines': [],
            'dietary_restrictions': [],
            'disliked_ingredients': [],
            'cooking_skill': 'intermediate',
            'cooking_time_preference': 'medium',  # quick, medium, long
            'serving_size': 4,
            'liked_recipes': [],
            'saved_recipes': [],
            'recipe_history': []
        }

    def save(self):
        """Save profile to file"""
        with open(self.profile_path, 'w') as f:
            json.dump(self.profile, indent=2, fp=f)

    def update_preferences(self, **kwargs):
        """Update user preferences"""
        for key, value in kwargs.items():
            if key in self.profile:
                self.profile[key] = value
        self.save()

    def add_favorite_cuisine(self, cuisine: str):
        """Add a favorite cuisine"""
        if cuisine not in self.profile['favorite_cuisines']:
            self.profile['favorite_cuisines'].append(cuisine)
            self.save()

    def add_dietary_restriction(self, restriction: str):
        """Add a dietary restriction"""
        if restriction not in self.profile['dietary_restrictions']:
            self.profile['dietary_restrictions'].append(restriction)
            self.save()

    def like_recipe(self, recipe_id: str):
        """Mark a recipe as liked"""
        if recipe_id not in self.profile['liked_recipes']:
            self.profile['liked_recipes'].append(recipe_id)
            self.save()

    def save_recipe(self, recipe_id: str):
        """Save a recipe for later"""
        if recipe_id not in self.profile['saved_recipes']:
            self.profile['saved_recipes'].append(recipe_id)
            self.save()

    def add_to_history(self, recipe_id: str):
        """Add recipe to history"""
        self.profile['recipe_history'].append({
            'recipe_id': recipe_id,
            'timestamp': str(Path.ctime(Path(__file__)))
        })
        if len(self.profile['recipe_history']) > 100:
            self.profile['recipe_history'] = self.profile['recipe_history'][-100:]
        self.save()

    def get_preferences(self) -> Dict:
        """Get all user preferences"""
        return self.profile.copy()
