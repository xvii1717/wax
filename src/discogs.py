import os
import requests
from dotenv import load_dotenv

# Load the environment variable from the .env file
load_dotenv()
api_key = os.getenv("DISCOG_AUTH_TOKEN")

# A function that accesses the Discogs API to find viable album matches. Returns releases that match the given parameter
# @Param query : the artist or album to be searched on Discogs
def search_releases(query):
    # Sets up the standardized headers and url for Discogs API search calls
    headers= {
        "User-Agent": "Wax/1.0",
        "Authorization": f"Discogs token={api_key}"
    }

    url="https://api.discogs.com/database/search"

    #Load the search parameters. Always searching for releases of the vinyl format, and only displaying the top 5 results
    params = {
        "q": query,
        "type": "release",
        "format": "vinyl",
        "per_page": 5
    }

    #gather the information from Discogs and convert it to JSON
    response = requests.get(url, headers=headers, params=params)
    data = response.json()
    
    #Only return the results (and not the superfluous metadata) from the data gathered, or an empty list if no releases were found. 
    return data.get("results", [])

def get_release(release_id):
    # Sets up the standardized headers for Discogs API calls
    headers= {
        "User-Agent": "Wax/1.0",
        "Authorization": f"Discogs token={api_key}"
    }

    #Load the search url for the specific release ID
    url = f"https://api.discogs.com/releases/{release_id}"
    response = requests.get(url, headers=headers)
    data = response.json()

    #return the parsed version of the release data, which includes only the relevant information for the user
    return parse_release(data)

#Parse the release data from Discogs and return a dictionary with relevant information
def parse_release(data):
    #Uses a list comprehension to parse the artists and return a string of all artists involved in the release
    artists_list = [artist['name'] for artist in data.get('artists', [])]
    artists = ', '.join(artists_list)

    #Uses a loop to parse the tracklist and return a list of dictionaries with relevant information for each track
    clean_tracklist = []
    for track in data.get('tracklist'):
        clean_tracklist.append(
            {
                'position': track.get('position', 'Unknown Position'),
                'title': track.get('title', 'Unknown Title'),
                'duration': track.get('duration', 'Unknown Duration')
            }
        )

    return {
        'title': data.get('title', 'Unknown Title'),
        'artists': artists,
        'year': data.get('year', 'Unknown Year'),
        'tracklist': clean_tracklist,
        'genres': data.get('genres', []),
        'styles': data.get('styles', []),
        'id': data.get('id', 'Unknown ID')
    }
