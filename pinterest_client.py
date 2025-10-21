"""
Pinterest API client for fetching recipe pins
"""
import requests
import json
import time
from typing import List, Dict, Optional
from pathlib import Path
from config import PINTEREST_ACCESS_TOKEN, CACHE_DIR


class PinterestClient:
    """Client for interacting with Pinterest API"""

    def __init__(self, access_token: str = PINTEREST_ACCESS_TOKEN):
        self.access_token = access_token
        self.base_url = "https://api.pinterest.com/v5"
        self.cache_dir = CACHE_DIR
        self.session = requests.Session()

        if access_token:
            self.session.headers.update({
                'Authorization': f'Bearer {access_token}',
                'Content-Type': 'application/json'
            })

    def search_recipes(self, query: str, limit: int = 25) -> List[Dict]:
        """
        Search for recipe pins on Pinterest

        Args:
            query: Search query (e.g., "easy dinner recipes")
            limit: Maximum number of results

        Returns:
            List of recipe pin data
        """
        if not self.access_token:
            # Return mock data if no API token
            return self._get_mock_recipes(query, limit)

        try:
            endpoint = f"{self.base_url}/search/pins"
            params = {
                'query': query,
                'limit': limit
            }

            response = self.session.get(endpoint, params=params)
            response.raise_for_status()

            data = response.json()
            return self._parse_pins(data.get('items', []))

        except requests.RequestException as e:
            print(f"API request failed: {e}")
            return self._get_mock_recipes(query, limit)

    def get_board_pins(self, board_id: str, limit: int = 25) -> List[Dict]:
        """
        Get pins from a specific Pinterest board

        Args:
            board_id: Pinterest board ID
            limit: Maximum number of results

        Returns:
            List of recipe pin data
        """
        if not self.access_token:
            return self._get_mock_recipes("board recipes", limit)

        try:
            endpoint = f"{self.base_url}/boards/{board_id}/pins"
            params = {'limit': limit}

            response = self.session.get(endpoint, params=params)
            response.raise_for_status()

            data = response.json()
            return self._parse_pins(data.get('items', []))

        except requests.RequestException as e:
            print(f"API request failed: {e}")
            return self._get_mock_recipes("board recipes", limit)

    def _parse_pins(self, pins: List[Dict]) -> List[Dict]:
        """Parse Pinterest pin data into standardized format"""
        parsed_recipes = []

        for pin in pins:
            recipe = {
                'id': pin.get('id', ''),
                'title': pin.get('title', 'Untitled Recipe'),
                'description': pin.get('description', ''),
                'image_url': pin.get('media', {}).get('images', {}).get('original', {}).get('url', ''),
                'link': pin.get('link', ''),
                'board_name': pin.get('board', {}).get('name', ''),
                'creator': pin.get('creator', {}).get('username', 'Unknown'),
                'save_count': pin.get('save_count', 0),
                'tags': []
            }
            parsed_recipes.append(recipe)

        return parsed_recipes

    def _get_mock_recipes(self, query: str, limit: int) -> List[Dict]:
        """
        Generate mock recipe data for development/testing
        Used when Pinterest API credentials are not available
        """
        mock_recipes = [
            {
                'id': 'mock_001',
                'title': 'One-Pot Creamy Tuscan Chicken',
                'description': 'Creamy, garlicky chicken with sun-dried tomatoes and spinach. Ready in 30 minutes!',
                'image_url': 'https://images.unsplash.com/photo-1598103442097-8b74394b95c6',
                'link': 'https://pinterest.com/pin/mock_001',
                'cuisine': 'Italian',
                'tags': ['easy', 'quick', 'italian', 'chicken', 'creamy'],
                'cooking_time': 30,
                'difficulty': 'easy',
                'save_count': 15420
            },
            {
                'id': 'mock_002',
                'title': 'Sheet Pan Honey Garlic Salmon',
                'description': 'Healthy salmon with roasted vegetables. Perfect weeknight dinner!',
                'image_url': 'https://images.unsplash.com/photo-1467003909585-2f8a72700288',
                'link': 'https://pinterest.com/pin/mock_002',
                'cuisine': 'American',
                'tags': ['healthy', 'salmon', 'sheet-pan', 'easy'],
                'cooking_time': 25,
                'difficulty': 'easy',
                'save_count': 12350
            },
            {
                'id': 'mock_003',
                'title': 'Authentic Chicken Tikka Masala',
                'description': 'Rich and creamy Indian curry with tender chicken pieces.',
                'image_url': 'https://images.unsplash.com/photo-1565557623262-b51c2513a641',
                'link': 'https://pinterest.com/pin/mock_003',
                'cuisine': 'Indian',
                'tags': ['indian', 'curry', 'chicken', 'spicy'],
                'cooking_time': 45,
                'difficulty': 'medium',
                'save_count': 18900
            },
            {
                'id': 'mock_004',
                'title': 'Easy Vegetarian Tacos',
                'description': 'Colorful veggie tacos with black beans, corn, and avocado.',
                'image_url': 'https://images.unsplash.com/photo-1565299585323-38d6b0865b47',
                'link': 'https://pinterest.com/pin/mock_004',
                'cuisine': 'Mexican',
                'tags': ['vegetarian', 'mexican', 'tacos', 'easy', 'healthy'],
                'cooking_time': 20,
                'difficulty': 'easy',
                'save_count': 9800
            },
            {
                'id': 'mock_005',
                'title': 'Classic Pad Thai',
                'description': 'Restaurant-quality Thai noodles made at home.',
                'image_url': 'https://images.unsplash.com/photo-1559314809-0d155014e29e',
                'link': 'https://pinterest.com/pin/mock_005',
                'cuisine': 'Thai',
                'tags': ['thai', 'noodles', 'pad-thai', 'asian'],
                'cooking_time': 35,
                'difficulty': 'medium',
                'save_count': 14200
            },
            {
                'id': 'mock_006',
                'title': 'Mediterranean Quinoa Bowl',
                'description': 'Healthy bowl with quinoa, chickpeas, cucumber, and tahini dressing.',
                'image_url': 'https://images.unsplash.com/photo-1546069901-ba9599a7e63c',
                'link': 'https://pinterest.com/pin/mock_006',
                'cuisine': 'Mediterranean',
                'tags': ['healthy', 'vegan', 'mediterranean', 'bowl', 'quinoa'],
                'cooking_time': 25,
                'difficulty': 'easy',
                'save_count': 11500
            },
            {
                'id': 'mock_007',
                'title': 'Beef and Broccoli Stir Fry',
                'description': 'Better than takeout! Tender beef with crisp broccoli in savory sauce.',
                'image_url': 'https://images.unsplash.com/photo-1603360946369-dc9bb6258143',
                'link': 'https://pinterest.com/pin/mock_007',
                'cuisine': 'Asian',
                'tags': ['asian', 'stir-fry', 'beef', 'quick', 'easy'],
                'cooking_time': 20,
                'difficulty': 'easy',
                'save_count': 16700
            },
            {
                'id': 'mock_008',
                'title': 'Caprese Stuffed Chicken',
                'description': 'Juicy chicken breasts stuffed with mozzarella, tomatoes, and basil.',
                'image_url': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d',
                'link': 'https://pinterest.com/pin/mock_008',
                'cuisine': 'Italian',
                'tags': ['italian', 'chicken', 'caprese', 'impressive'],
                'cooking_time': 40,
                'difficulty': 'medium',
                'save_count': 13400
            },
            {
                'id': 'mock_009',
                'title': 'Vegan Buddha Bowl',
                'description': 'Nutrient-packed bowl with roasted vegetables, chickpeas, and tahini.',
                'image_url': 'https://images.unsplash.com/photo-1512621776951-a57141f2eefd',
                'link': 'https://pinterest.com/pin/mock_009',
                'cuisine': 'Vegan',
                'tags': ['vegan', 'healthy', 'bowl', 'plant-based'],
                'cooking_time': 30,
                'difficulty': 'easy',
                'save_count': 10200
            },
            {
                'id': 'mock_010',
                'title': 'Shrimp Scampi Pasta',
                'description': 'Classic Italian-American pasta with garlic butter shrimp.',
                'image_url': 'https://images.unsplash.com/photo-1621996346565-e3dbc646d9a9',
                'link': 'https://pinterest.com/pin/mock_010',
                'cuisine': 'Italian',
                'tags': ['italian', 'pasta', 'shrimp', 'quick', 'garlic'],
                'cooking_time': 25,
                'difficulty': 'easy',
                'save_count': 19500
            },
            {
                'id': 'mock_011',
                'title': 'Korean Bibimbap',
                'description': 'Colorful rice bowl with seasoned vegetables and gochujang sauce.',
                'image_url': 'https://images.unsplash.com/photo-1553621042-f6e147245754',
                'link': 'https://pinterest.com/pin/mock_011',
                'cuisine': 'Asian',
                'tags': ['korean', 'rice-bowl', 'healthy', 'vegetables'],
                'cooking_time': 40,
                'difficulty': 'medium',
                'save_count': 8900
            },
            {
                'id': 'mock_012',
                'title': 'Greek Lemon Chicken',
                'description': 'Marinated chicken with lemon, oregano, and olive oil.',
                'image_url': 'https://images.unsplash.com/photo-1598103442097-8b74394b95c6',
                'link': 'https://pinterest.com/pin/mock_012',
                'cuisine': 'Greek',
                'tags': ['greek', 'chicken', 'mediterranean', 'lemon'],
                'cooking_time': 35,
                'difficulty': 'easy',
                'save_count': 12100
            },
            {
                'id': 'mock_013',
                'title': 'Black Bean Enchiladas',
                'description': 'Cheesy vegetarian enchiladas with homemade sauce.',
                'image_url': 'https://images.unsplash.com/photo-1599974568853-aa8a46ef0e3b',
                'link': 'https://pinterest.com/pin/mock_013',
                'cuisine': 'Mexican',
                'tags': ['mexican', 'vegetarian', 'enchiladas', 'comfort-food'],
                'cooking_time': 45,
                'difficulty': 'medium',
                'save_count': 11800
            },
            {
                'id': 'mock_014',
                'title': 'Thai Green Curry',
                'description': 'Aromatic green curry with vegetables and coconut milk.',
                'image_url': 'https://images.unsplash.com/photo-1455619452474-d2be8b1e70cd',
                'link': 'https://pinterest.com/pin/mock_014',
                'cuisine': 'Thai',
                'tags': ['thai', 'curry', 'coconut', 'spicy'],
                'cooking_time': 30,
                'difficulty': 'medium',
                'save_count': 15600
            },
            {
                'id': 'mock_015',
                'title': 'Cajun Chicken Pasta',
                'description': 'Spicy Cajun chicken with creamy pasta sauce.',
                'image_url': 'https://images.unsplash.com/photo-1621996346565-e3dbc646d9a9',
                'link': 'https://pinterest.com/pin/mock_015',
                'cuisine': 'American',
                'tags': ['cajun', 'pasta', 'spicy', 'chicken', 'creamy'],
                'cooking_time': 30,
                'difficulty': 'easy',
                'save_count': 17300
            }
        ]

        # Filter based on query keywords
        if query and query != "board recipes":
            query_lower = query.lower()
            filtered = [
                r for r in mock_recipes
                if query_lower in r['title'].lower() or
                   query_lower in r['description'].lower() or
                   any(query_lower in tag for tag in r['tags'])
            ]
            if filtered:
                return filtered[:limit]

        return mock_recipes[:limit]
