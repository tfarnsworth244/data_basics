# Pinterest Recipe Recommender

Your personalized weekly dinner playlist, powered by Pinterest - just like Spotify's Discover Weekly, but for recipes!

## Overview

The Pinterest Recipe Recommender is an intelligent system that curates personalized dinner recipe recommendations based on your preferences, dietary restrictions, and cooking style. It analyzes Pinterest recipes and generates a weekly "playlist" of meals tailored just for you.

## Features

- **Personalized Recommendations**: Get 7 dinner recipes each week based on your preferences
- **Smart Filtering**: Respects dietary restrictions, cooking time preferences, and skill level
- **Diverse Selection**: Ensures variety in cuisines and cooking styles
- **User Preferences**: Customize your experience with detailed preference settings
- **Pinterest Integration**: Leverages Pinterest's vast recipe database (works with mock data for development)
- **Recipe Discovery**: Search for specific recipes by keyword
- **Save & Like**: Track your favorite recipes and build your collection

## How It Works

The recommender uses a sophisticated scoring algorithm that considers:
- Your favorite cuisines
- Dietary restrictions (vegetarian, vegan, gluten-free, etc.)
- Cooking time preferences (quick, medium, or long)
- Your cooking skill level
- Recipe popularity on Pinterest
- Previously liked recipes
- Diversity in recommendations

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd data_basics
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. (Optional) Set up Pinterest API credentials:
```bash
cp .env.example .env
# Edit .env and add your Pinterest API credentials
```

**Note**: The app works perfectly fine without Pinterest API credentials using mock recipe data. To get real Pinterest data, you'll need to register for API access at https://developers.pinterest.com/

## Usage

### First Time Setup

Set up your preferences (cuisines, dietary restrictions, cooking time, skill level):

```bash
python recipe_recommender.py setup
```

### Get Your Weekly Playlist

View this week's personalized recipe recommendations:

```bash
python recipe_recommender.py playlist
```

Or specify how many recipes you want:

```bash
python recipe_recommender.py playlist -n 10
```

### View Your Preferences

See your current preference settings:

```bash
python recipe_recommender.py preferences
```

### Search for Recipes

Find specific recipes by keyword:

```bash
python recipe_recommender.py search "chicken pasta"
python recipe_recommender.py search "vegan tacos"
```

### Like or Save Recipes

Like a recipe from your playlist (by number):

```bash
python recipe_recommender.py like 3
```

Save a recipe for later:

```bash
python recipe_recommender.py save 5
```

## Example Output

```
======================================================================
  YOUR WEEKLY DINNER PLAYLIST
  Generated on: October 21, 2025
======================================================================

1. One-Pot Creamy Tuscan Chicken
   Creamy, garlicky chicken with sun-dried tomatoes and spinach. Ready in 30 minutes!...
   Cuisine: Italian | Time: 30 min | Difficulty: easy
   Tags: #easy, #quick, #italian, #chicken, #creamy
   Link: https://pinterest.com/pin/mock_001
   Saved 15,420 times on Pinterest

2. Sheet Pan Honey Garlic Salmon
   Healthy salmon with roasted vegetables. Perfect weeknight dinner!...
   Cuisine: American | Time: 25 min | Difficulty: easy
   Tags: #healthy, #salmon, #sheet-pan, #easy
   Link: https://pinterest.com/pin/mock_002
   Saved 12,350 times on Pinterest

...

======================================================================

Found 7 delicious recipes for you!

Actions:
  - Use 'recipe-recommender like <number>' to like a recipe
  - Use 'recipe-recommender save <number>' to save a recipe
  - Use 'recipe-recommender preferences' to update your preferences
======================================================================
```

## Project Structure

```
data_basics/
├── recipe_recommender.py    # Main CLI application
├── recommender.py           # Recommendation algorithm
├── pinterest_client.py      # Pinterest API integration
├── user_profile.py          # User preferences management
├── config.py                # Configuration settings
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## Architecture

### Components

1. **Recipe Recommender App** (`recipe_recommender.py`)
   - Main CLI interface
   - Handles user commands and displays output

2. **Recommendation Engine** (`recommender.py`)
   - Scoring algorithm for recipes
   - Diversity ensuring logic
   - Weekly playlist generation

3. **Pinterest Client** (`pinterest_client.py`)
   - Pinterest API integration
   - Mock data generator for development
   - Recipe data parsing and normalization

4. **User Profile** (`user_profile.py`)
   - Preference storage and management
   - Recipe history tracking
   - Like/save functionality

### Data Flow

1. User sets preferences (cuisines, dietary needs, etc.)
2. Recommender fetches diverse recipes from Pinterest
3. Recipes are scored based on user preferences
4. Top-scored recipes are selected with diversity constraints
5. Weekly playlist is presented to the user

## Customization

### Adding New Recipe Categories

Edit `config.py` to add more cuisine types or meal categories:

```python
RECIPE_CATEGORIES = [
    'Italian',
    'Mexican',
    # Add your categories here
]
```

### Adjusting Recommendation Algorithm

Modify the scoring weights in `recommender.py` to change how recipes are ranked:

```python
# Boost for favorite cuisines
if cuisine in favorite_cuisines:
    score += 30  # Adjust this value
```

## Development

### Working with Mock Data

The system includes 15 diverse mock recipes that simulate Pinterest API responses. This allows you to:
- Test the application without API credentials
- Develop and debug the recommendation algorithm
- Demo the system without rate limits

### Integrating Real Pinterest API

1. Register at https://developers.pinterest.com/
2. Create an app and get API credentials
3. Add credentials to `.env` file
4. The `pinterest_client.py` will automatically use real API when credentials are available

## Future Enhancements

Potential improvements for the system:
- Web interface with recipe images
- Email delivery of weekly playlists
- Shopping list generation from selected recipes
- Social sharing of recipe collections
- Machine learning-based personalization
- Ingredient-based recipe filtering
- Nutrition information integration
- Meal planning calendar
- Recipe ratings and reviews

## Contributing

Contributions are welcome! Areas for improvement:
- Enhanced recommendation algorithms
- Better Pinterest API integration
- UI/UX improvements
- Additional data sources
- Testing and documentation

## License

This project is provided as-is for educational and personal use.

## Acknowledgments

- Inspired by Spotify's recommendation system
- Recipe data from Pinterest
- Built with Python and passion for good food

## Support

For issues, questions, or suggestions, please open an issue in the repository.

---

**Enjoy your personalized recipe recommendations!**