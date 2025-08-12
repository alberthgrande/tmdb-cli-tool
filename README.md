# TMDB CLI Tool 🎬

A command-line interface tool for fetching movie information from The Movie Database (TMDB) API. Get popular, top-rated, now playing, and upcoming movies directly in your terminal with beautiful formatting.

## Features

- 🎯 Fetch different types of movies (popular, top-rated, now playing, upcoming)
- 🎨 Clean, formatted output with movie details
- ⚡ Fast and efficient API calls
- 🛡️ Comprehensive error handling
- 🔧 Easy to use command-line interface
- 🌟 Movie ratings and release dates
- 📝 Movie overviews and descriptions

## Prerequisites

- Python 3.6 or higher
- TMDB API key (free registration required)

## Installation

1. **Clone or download the project files:**

   - `tmdb_cli.py` (main application)
   - `requirements.txt` (dependencies)

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Get your TMDB API key:**

   - Visit [TMDB API Settings](https://www.themoviedb.org/settings/api)
   - Create a free account if you don't have one
   - Request an API key (it's free!)

4. **Set up your API key (recommended):**

   ```bash
   export TMDB_API_KEY="your_api_key_here"
   ```

   Or add it to your shell profile (`.bashrc`, `.zshrc`, etc.):

   ```bash
   echo 'export TMDB_API_KEY="your_api_key_here"' >> ~/.bashrc
   source ~/.bashrc
   ```

## Usage

### Basic Usage

```bash
python tmdb_cli.py --type [MOVIE_TYPE]
```

### Available Movie Types

- `popular` - Get currently popular movies
- `top` - Get top-rated movies of all time
- `playing` - Get movies currently playing in theaters
- `upcoming` - Get upcoming movie releases

### Examples

```bash
# Get popular movies
python tmdb_cli.py --type popular

# Get top-rated movies
python tmdb_cli.py --type top

# Get now playing movies
python tmdb_cli.py --type playing

# Get upcoming movies
python tmdb_cli.py --type upcoming
```

### Making it Executable (Optional)

To use the tool without typing `python` each time:

1. **Make the script executable:**

   ```bash
   chmod +x tmdb_cli.py
   ```

2. **Add to your PATH or create an alias:**

   ```bash
   # Option 1: Create an alias
   alias tmdb-app='python /path/to/tmdb_cli.py'

   # Option 2: Copy to a directory in your PATH
   cp tmdb_cli.py /usr/local/bin/tmdb-app
   ```

3. **Now you can use it like this:**
   ```bash
   tmdb-app --type popular
   tmdb-app --type top
   tmdb-app --type playing
   tmdb-app --type upcoming
   ```

## Sample Output

```
🎬 POPULAR MOVIES
============================================================

1. Avatar: The Way of Water
   Release Date: December 16, 2022
   Rating: ⭐ 7.6/10
   Overview: Set more than a decade after the events of the first film...
   ────────────────────────────────────────────────────────

2. Black Panther: Wakanda Forever
   Release Date: November 11, 2022
   Rating: ⭐ 7.3/10
   Overview: Queen Ramonda, Shuri, M'Baku, Okoye and the Dora Milaje...
   ────────────────────────────────────────────────────────

Showing 20 movies
```

## Error Handling

The application gracefully handles various error scenarios:

- **Network issues**: Timeout and connection errors
- **Invalid API key**: Clear error messages
- **API rate limiting**: Proper HTTP error handling
- **Invalid JSON responses**: JSON parsing errors
- **Missing data**: Handles missing movie information

## API Key Setup Options

### Option 1: Environment Variable (Recommended)

```bash
export TMDB_API_KEY="your_api_key_here"
python tmdb_cli.py --type popular
```

### Option 2: Interactive Input

If no environment variable is set, the tool will prompt you to enter your API key:

```bash
python tmdb_cli.py --type popular
# You'll be prompted: "Please enter your TMDB API key:"
```

## Project Structure

```
tmdb-cli-tool/
├── tmdb_cli.py          # Main application
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Dependencies

- **requests**: For making HTTP requests to the TMDB API
- **Python standard library**: argparse, json, sys, os, datetime, typing

## TMDB API Endpoints Used

- **Popular Movies**: `/movie/popular`
- **Top Rated Movies**: `/movie/top_rated`
- **Now Playing Movies**: `/movie/now_playing`
- **Upcoming Movies**: `/movie/upcoming`

## Troubleshooting

### Common Issues

1. **"ModuleNotFoundError: No module named 'requests'"**

   ```bash
   pip install requests
   ```

2. **"Error fetching data from TMDB API: 401"**

   - Check your API key is correct
   - Ensure the API key is active

3. **"Connection timeout"**

   - Check your internet connection
   - Try again in a few moments

4. **"No movies found"**
   - This is rare but can happen if the API returns empty results
   - Try a different movie type

### Getting Help

```bash
python tmdb_cli.py --help
```

## Contributing

Feel free to contribute to this project by:

- Adding new features (e.g., search functionality, movie details)
- Improving error handling
- Enhancing the display format
- Adding configuration options

## License

This project is open source. The Movie Database (TMDB) API is used under their terms of service.

## API Attribution

This product uses the TMDB API but is not endorsed or certified by TMDB.

---

**Enjoy exploring movies with your new CLI tool!** 🍿

[TMDB CLI Tool](https://roadmap.sh/projects/tmdb-cli)
