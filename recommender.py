"""
Recipe recommendation algorithm
"""
import random
from typing import List, Dict, Set
from collections import Counter
from user_profile import UserProfile
from pinterest_client import PinterestClient


class RecipeRecommender:
    """Recommendation engine for recipes"""

    def __init__(self, user_profile: UserProfile, pinterest_client: PinterestClient):
        self.user_profile = user_profile
        self.pinterest_client = pinterest_client

    def get_weekly_recommendations(self, num_recipes: int = 7) -> List[Dict]:
        """
        Generate weekly recipe recommendations

        Args:
            num_recipes: Number of recipes to recommend

        Returns:
            List of recommended recipes
        """
        preferences = self.user_profile.get_preferences()
        all_recipes = self._fetch_diverse_recipes(preferences)

        # Score and rank recipes
        scored_recipes = self._score_recipes(all_recipes, preferences)

        # Filter out recently viewed recipes
        recent_ids = set(r['recipe_id'] for r in preferences['recipe_history'][-20:])
        filtered_recipes = [r for r in scored_recipes if r['id'] not in recent_ids]

        # Ensure diversity in recommendations
        recommendations = self._ensure_diversity(filtered_recipes, num_recipes)

        return recommendations[:num_recipes]

    def _fetch_diverse_recipes(self, preferences: Dict) -> List[Dict]:
        """Fetch a diverse set of recipes based on preferences"""
        all_recipes = []

        # Fetch recipes based on favorite cuisines
        favorite_cuisines = preferences.get('favorite_cuisines', [])
        if favorite_cuisines:
            for cuisine in favorite_cuisines[:3]:
                recipes = self.pinterest_client.search_recipes(
                    f"{cuisine} dinner recipes",
                    limit=10
                )
                all_recipes.extend(recipes)

        # Fetch based on cooking time preference
        time_pref = preferences.get('cooking_time_preference', 'medium')
        time_queries = {
            'quick': 'quick easy dinner recipes 30 minutes',
            'medium': 'dinner recipes',
            'long': 'gourmet dinner recipes'
        }
        recipes = self.pinterest_client.search_recipes(
            time_queries.get(time_pref, 'dinner recipes'),
            limit=15
        )
        all_recipes.extend(recipes)

        # Fetch based on dietary restrictions
        dietary = preferences.get('dietary_restrictions', [])
        for restriction in dietary[:2]:
            recipes = self.pinterest_client.search_recipes(
                f"{restriction} dinner recipes",
                limit=10
            )
            all_recipes.extend(recipes)

        # Add some trending/popular recipes
        trending = self.pinterest_client.search_recipes(
            "trending dinner recipes",
            limit=10
        )
        all_recipes.extend(trending)

        # Remove duplicates based on recipe ID
        unique_recipes = {}
        for recipe in all_recipes:
            if recipe['id'] not in unique_recipes:
                unique_recipes[recipe['id']] = recipe

        return list(unique_recipes.values())

    def _score_recipes(self, recipes: List[Dict], preferences: Dict) -> List[Dict]:
        """
        Score recipes based on user preferences

        Args:
            recipes: List of recipe dictionaries
            preferences: User preferences

        Returns:
            List of recipes sorted by score (highest first)
        """
        scored = []

        favorite_cuisines = set(preferences.get('favorite_cuisines', []))
        liked_recipes = set(preferences.get('liked_recipes', []))
        dietary_restrictions = set(preferences.get('dietary_restrictions', []))
        disliked_ingredients = set(preferences.get('disliked_ingredients', []))

        for recipe in recipes:
            score = 0

            # Base score from save count (popularity)
            save_count = recipe.get('save_count', 0)
            score += min(save_count / 1000, 50)

            # Boost for favorite cuisines
            cuisine = recipe.get('cuisine', '')
            if cuisine in favorite_cuisines:
                score += 30

            # Boost for matching tags with dietary restrictions
            tags = recipe.get('tags', [])
            for restriction in dietary_restrictions:
                if restriction.lower() in [t.lower() for t in tags]:
                    score += 25

            # Penalty for disliked ingredients
            description = recipe.get('description', '').lower()
            title = recipe.get('title', '').lower()
            for ingredient in disliked_ingredients:
                if ingredient.lower() in description or ingredient.lower() in title:
                    score -= 40

            # Boost for previously liked similar recipes
            if recipe['id'] in liked_recipes:
                score += 100

            # Cooking time preference
            cooking_time = recipe.get('cooking_time', 30)
            time_pref = preferences.get('cooking_time_preference', 'medium')

            if time_pref == 'quick' and cooking_time <= 30:
                score += 20
            elif time_pref == 'medium' and 30 < cooking_time <= 60:
                score += 20
            elif time_pref == 'long' and cooking_time > 60:
                score += 20

            # Difficulty matching skill level
            difficulty = recipe.get('difficulty', 'medium')
            skill = preferences.get('cooking_skill', 'intermediate')

            if (skill == 'beginner' and difficulty == 'easy') or \
               (skill == 'intermediate' and difficulty in ['easy', 'medium']) or \
               (skill == 'advanced'):
                score += 15

            recipe['recommendation_score'] = score
            scored.append(recipe)

        # Sort by score descending
        scored.sort(key=lambda x: x.get('recommendation_score', 0), reverse=True)

        return scored

    def _ensure_diversity(self, recipes: List[Dict], num_needed: int) -> List[Dict]:
        """
        Ensure diversity in recommendations (variety of cuisines, cooking times, etc.)

        Args:
            recipes: Scored and sorted recipes
            num_needed: Number of recipes needed

        Returns:
            Diverse list of recipes
        """
        if len(recipes) <= num_needed:
            return recipes

        selected = []
        cuisine_counts = Counter()
        tag_counts = Counter()

        # Take top recipes while maintaining diversity
        for recipe in recipes:
            if len(selected) >= num_needed:
                break

            cuisine = recipe.get('cuisine', 'Other')
            tags = recipe.get('tags', [])

            # Check if this recipe adds diversity
            adds_diversity = (
                cuisine_counts[cuisine] < 2 or  # Max 2 per cuisine
                len(selected) < num_needed * 0.7  # Allow duplicates for last 30%
            )

            if adds_diversity:
                selected.append(recipe)
                cuisine_counts[cuisine] += 1
                for tag in tags:
                    tag_counts[tag] += 1

        # If we don't have enough, add more regardless of diversity
        if len(selected) < num_needed:
            remaining = [r for r in recipes if r not in selected]
            selected.extend(remaining[:num_needed - len(selected)])

        return selected

    def get_recipe_details(self, recipe_id: str) -> Dict:
        """Get detailed information about a specific recipe"""
        # In a real implementation, this would fetch from Pinterest
        # For now, return placeholder
        return {
            'id': recipe_id,
            'message': 'Recipe details would be fetched from Pinterest API'
        }
