import argparse
import requests
import json
import sys
import os
from typing import Dict, List, Optional
from datetime import datetime


class TMDBClient:
    """Client for interacting with TMDB API"""

    BASE_URL = "https://api.themoviedb.org/3"

    def __init__(self, api_key: str):
        """Initialize the TMDB client with an API key."""
        self.api_key = api_key
        self.session = requests.Session()
        self.session.params = {"api_key": self.api_key}

    def _make_request(self, endpoint: str) -> Optional[Dict]:
        """Make a request to TMDB API with error handling."""
        url = f"{self.BASE_URL}/{endpoint}"

        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()  # Raise an error for HTTP errors
            return response.json()

        except requests.exceptions.RequestException as e:
            print(f"Error making request to TMDB API: {e}")
            return None

        except json.JSONDecodeError:
            print("Error: Invalid JSON response from TMDB API.")
            return None

    def get_popular_movies(self) -> Optional[List[Dict]]:
        """Fetch popular movies."""
        data = self._make_request("movie/popular")
        return data.get("results") if data else None

    def get_top_rated_movies(self) -> Optional[List[Dict]]:
        """Fetch top-rated movies."""
        data = self._make_request("movie/top_rated")
        return data.get("results") if data else None

    def get_now_playing_movies(self) -> Optional[List[Dict]]:
        """Fetch now playing movies."""
        data = self._make_request("movie/now_playing")
        return data.get("results") if data else None

    def get_upcoming_movies(self) -> Optional[List[Dict]]:
        """Fetch upcoming movies."""
        data = self._make_request("movie/upcoming")
        return data.get("results") if data else None


class MovieDisplay:
    """Handles formatting and displaying movie information."""

    @staticmethod
    def format_movies(movies: List[Dict], index: int) -> str:
        """Format and display a list of movies."""
        # for movie in movies:
        #     title = movie.get("title", "Unknown Title")
        #     release_date = movie.get("release_date", "Unknown Release Date")
        #     print(f"Title: {title}")
        #     print(f"Release Date: {release_date}")
        #     print("-" * 40)

        title = movies.get("title", "Unknown Title")
        release_date = movies.get("release_date", "Unknown Release Date")
        rating = movies.get("vote_average", "No Rating")
        overview = movies.get("overview", "No Overview Available")

        # Format release date
        if release_date:
            try:
                date_object = datetime.strptime(release_date, "%Y-%m-%d")
                release_date = date_object.strftime("%B %d, %Y")
            except ValueError:
                pass

        # Truncalte overview if too long
        if len(overview) > 150:
            overview = overview[:147] + "..."

        return f"""
            {index}. {title}
            Release Date: {release_date}
            Rating: {rating}/10
            Overview: {overview}{'-' * 60}
        """

    @staticmethod
    def display_movies(movies: List[Dict], movie_type: str):
        """Display a list of movies with formatting."""

        if not movies:
            print(f"No {movie_type} movies found.")
            return

        print(f"\n🎬 {movie_type.upper()} MOVIES")
        print("=" * 60)

        for i, movie in enumerate(movies[:20], 1):  # Limit to top 20
            print(MovieDisplay.format_movies(movie, i))

        print(f"\nShowing {min(len(movies), 20)} movies.\n")


def get_api_key() -> Optional[str]:
    """Get TMDB API key from environment variable or user input."""
    api_key = os.getenv("TMDB_API_KEY")

    if not api_key:
        print("TMDB API key not found in environment variable 'TMDB_API_KEY'.")
        print(
            "You can get a free API key from: https://www.themoviedb.org/settings/api"
        )
        api_key = input("Enter your TMDB API key: ")
    return api_key if api_key else None


def main():
    """Main CLI function."""
    parser = argparse.ArgumentParser(
        description="TMDB CLI Tool - Fetch movie data from The Movie Database",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
        
    Examples:
    %(prog)s --type popular     # Get popular movies
    %(prog)s --type top         # Get top-rated movies
    %(prog)s --type playing     # Get now playing movies
    %(prog)s --type upcoming    # Get upcoming movies
    
    """,
    )

    parser.add_argument(
        "--type",
        choices=["popular", "top", "playing", "upcoming"],
        required=True,
        help="Type of movies to fetch",
    )

    args = parser.parse_args()

    # Get API key
    api_key = get_api_key()
    if not api_key:
        print("Error: TMDB API key is required to use this tool.")
        sys.exit(1)

    # Initialize TMDB client
    client = TMDBClient(api_key)
    display = MovieDisplay()

    # Fetch and display movies based on type
    try:
        if args.type == "popular":
            movies = client.get_popular_movies()
            display.display_movies(movies, "Popular")
        elif args.type == "top":
            movies = client.get_top_rated_movies()
            display.display_movies(movies, "Top Rated")
        elif args.type == "playing":
            movies = client.get_now_playing_movies()
            display.display_movies(movies, "Now Playing")
        elif args.type == "upcoming":
            movies = client.get_upcoming_movies()
            display.display_movies(movies, "Upcoming")

        if movies is not None:
            display.display_movies(movies, args.type.capitalize())
        else:
            print(
                "Failed to fetch movie data. Please check your API key and internet connection."
            )
            sys.exit(1)

    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
