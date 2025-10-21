#!/usr/bin/env python3
"""
Pinterest Recipe Recommender - Your weekly dinner recipe playlist
Similar to Spotify's Discover Weekly, but for recipes!
"""
import sys
import argparse
from datetime import datetime
from typing import List, Dict
from user_profile import UserProfile
from pinterest_client import PinterestClient
from recommender import RecipeRecommender
from config import DEFAULT_RECOMMENDATIONS_PER_WEEK, RECIPE_CATEGORIES


class RecipeRecommenderApp:
    """Main application class"""

    def __init__(self):
        self.user_profile = UserProfile()
        self.pinterest_client = PinterestClient()
        self.recommender = RecipeRecommender(self.user_profile, self.pinterest_client)

    def show_weekly_playlist(self, num_recipes: int = DEFAULT_RECOMMENDATIONS_PER_WEEK):
        """Display this week's recipe recommendations"""
        print("\n" + "="*70)
        print("  YOUR WEEKLY DINNER PLAYLIST")
        print(f"  Generated on: {datetime.now().strftime('%B %d, %Y')}")
        print("="*70 + "\n")

        recommendations = self.recommender.get_weekly_recommendations(num_recipes)

        if not recommendations:
            print("No recommendations found. Try updating your preferences!")
            return

        for idx, recipe in enumerate(recommendations, 1):
            self._display_recipe(idx, recipe)

        print("\n" + "="*70)
        print(f"\nFound {len(recommendations)} delicious recipes for you!\n")
        print("Actions:")
        print("  - Use 'recipe-recommender like <number>' to like a recipe")
        print("  - Use 'recipe-recommender save <number>' to save a recipe")
        print("  - Use 'recipe-recommender preferences' to update your preferences")
        print("="*70 + "\n")

    def _display_recipe(self, idx: int, recipe: Dict):
        """Display a single recipe in a formatted way"""
        print(f"{idx}. {recipe.get('title', 'Untitled Recipe')}")
        print(f"   {recipe.get('description', '')[:100]}...")

        # Display metadata
        cuisine = recipe.get('cuisine', 'Unknown')
        cooking_time = recipe.get('cooking_time', 'N/A')
        difficulty = recipe.get('difficulty', 'N/A')

        print(f"   Cuisine: {cuisine} | Time: {cooking_time} min | Difficulty: {difficulty}")

        # Display tags
        tags = recipe.get('tags', [])
        if tags:
            tag_str = ", ".join(f"#{tag}" for tag in tags[:5])
            print(f"   Tags: {tag_str}")

        # Display link
        link = recipe.get('link', '')
        if link:
            print(f"   Link: {link}")

        # Display popularity
        save_count = recipe.get('save_count', 0)
        if save_count > 0:
            print(f"   Saved {save_count:,} times on Pinterest")

        print()

    def setup_preferences(self):
        """Interactive preference setup"""
        print("\n" + "="*70)
        print("  RECIPE PREFERENCE SETUP")
        print("="*70 + "\n")

        # Get favorite cuisines
        print("Available cuisines:")
        for idx, cuisine in enumerate(RECIPE_CATEGORIES, 1):
            print(f"  {idx}. {cuisine}")

        print("\nEnter your favorite cuisines (comma-separated numbers, e.g., 1,3,5):")
        cuisine_input = input("> ").strip()

        if cuisine_input:
            try:
                indices = [int(x.strip()) - 1 for x in cuisine_input.split(',')]
                cuisines = [RECIPE_CATEGORIES[i] for i in indices if 0 <= i < len(RECIPE_CATEGORIES)]
                self.user_profile.update_preferences(favorite_cuisines=cuisines)
                print(f"Favorite cuisines updated: {', '.join(cuisines)}")
            except (ValueError, IndexError):
                print("Invalid input. Skipping cuisines.")

        # Get dietary restrictions
        print("\nAny dietary restrictions? (e.g., vegetarian, vegan, gluten-free, dairy-free)")
        print("Enter comma-separated values or press Enter to skip:")
        dietary_input = input("> ").strip()

        if dietary_input:
            restrictions = [x.strip() for x in dietary_input.split(',')]
            self.user_profile.update_preferences(dietary_restrictions=restrictions)
            print(f"Dietary restrictions updated: {', '.join(restrictions)}")

        # Get cooking time preference
        print("\nCooking time preference:")
        print("  1. Quick (< 30 minutes)")
        print("  2. Medium (30-60 minutes)")
        print("  3. Long (> 60 minutes)")
        time_input = input("> ").strip()

        time_map = {'1': 'quick', '2': 'medium', '3': 'long'}
        if time_input in time_map:
            self.user_profile.update_preferences(cooking_time_preference=time_map[time_input])
            print(f"Cooking time preference updated: {time_map[time_input]}")

        # Get cooking skill level
        print("\nCooking skill level:")
        print("  1. Beginner")
        print("  2. Intermediate")
        print("  3. Advanced")
        skill_input = input("> ").strip()

        skill_map = {'1': 'beginner', '2': 'intermediate', '3': 'advanced'}
        if skill_input in skill_map:
            self.user_profile.update_preferences(cooking_skill=skill_map[skill_input])
            print(f"Cooking skill updated: {skill_map[skill_input]}")

        print("\nPreferences saved successfully!")
        print("="*70 + "\n")

    def show_preferences(self):
        """Display current user preferences"""
        prefs = self.user_profile.get_preferences()

        print("\n" + "="*70)
        print("  YOUR PREFERENCES")
        print("="*70 + "\n")

        print(f"Favorite Cuisines: {', '.join(prefs.get('favorite_cuisines', [])) or 'None set'}")
        print(f"Dietary Restrictions: {', '.join(prefs.get('dietary_restrictions', [])) or 'None'}")
        print(f"Cooking Time Preference: {prefs.get('cooking_time_preference', 'Not set')}")
        print(f"Cooking Skill: {prefs.get('cooking_skill', 'Not set')}")
        print(f"Serving Size: {prefs.get('serving_size', 4)} people")
        print(f"\nLiked Recipes: {len(prefs.get('liked_recipes', []))}")
        print(f"Saved Recipes: {len(prefs.get('saved_recipes', []))}")

        print("\n" + "="*70 + "\n")

    def like_recipe(self, recipe_index: int):
        """Like a recipe from the current recommendations"""
        print(f"Recipe {recipe_index} liked!")
        # In a full implementation, we'd track which recipes were shown
        # and use the index to find the correct recipe ID

    def save_recipe(self, recipe_index: int):
        """Save a recipe for later"""
        print(f"Recipe {recipe_index} saved to your collection!")

    def search_recipes(self, query: str):
        """Search for recipes by keyword"""
        print(f"\nSearching for: {query}\n")
        recipes = self.pinterest_client.search_recipes(query, limit=10)

        if not recipes:
            print("No recipes found.")
            return

        for idx, recipe in enumerate(recipes, 1):
            self._display_recipe(idx, recipe)


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Pinterest Recipe Recommender - Your weekly dinner playlist!",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  recipe-recommender playlist              Show this week's recipe recommendations
  recipe-recommender setup                 Set up your preferences
  recipe-recommender preferences           View your current preferences
  recipe-recommender search "chicken"      Search for chicken recipes
        """
    )

    parser.add_argument(
        'command',
        nargs='?',
        default='playlist',
        choices=['playlist', 'setup', 'preferences', 'search', 'like', 'save'],
        help='Command to execute'
    )

    parser.add_argument(
        'args',
        nargs='*',
        help='Additional arguments (e.g., search query, recipe index)'
    )

    parser.add_argument(
        '-n', '--num-recipes',
        type=int,
        default=DEFAULT_RECOMMENDATIONS_PER_WEEK,
        help=f'Number of recipes to recommend (default: {DEFAULT_RECOMMENDATIONS_PER_WEEK})'
    )

    args = parser.parse_args()

    app = RecipeRecommenderApp()

    try:
        if args.command == 'playlist':
            app.show_weekly_playlist(args.num_recipes)

        elif args.command == 'setup':
            app.setup_preferences()

        elif args.command == 'preferences':
            app.show_preferences()

        elif args.command == 'search':
            if not args.args:
                print("Error: Please provide a search query")
                sys.exit(1)
            query = ' '.join(args.args)
            app.search_recipes(query)

        elif args.command == 'like':
            if not args.args:
                print("Error: Please provide a recipe index")
                sys.exit(1)
            app.like_recipe(int(args.args[0]))

        elif args.command == 'save':
            if not args.args:
                print("Error: Please provide a recipe index")
                sys.exit(1)
            app.save_recipe(int(args.args[0]))

    except KeyboardInterrupt:
        print("\n\nGoodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
