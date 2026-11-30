import os
from django.core.files import images
import requests
import sys
from dotenv import load_dotenv

# Load the environment variable from the .env file
load_dotenv()
api_key = os.getenv("DISCOG_AUTH_TOKEN")

# A function that accesses the Discogs API to find viable album matches. Returns releases that match the given parameter
# @Param query : the artist or album to be searched on Discogs
def search_releases(query):
    url="https://api.discogs.com/database/search"

    #Load the search parameters. Always searching for releases of the vinyl format, and only displaying the top 5 results
    params = {
        "q": query,
        "type": "release",
        "format": "vinyl",
        "per_page": 5
    }

    #gather the information from Discogs and convert it to JSON
    data = _discogs_get(url, params=params)
    
    #Only return the results (and not the superfluous metadata) from the data gathered, or an empty list if no releases were found. 
    return data.get("results", [])

def get_release(release_id):
    #Load the search url for the specific release ID
    url = f"https://api.discogs.com/releases/{release_id}"
    data = _discogs_get(url)

    #return the parsed version of the release data, which includes only the relevant information for the user
    return parse_release(data)

#Parse the release data from Discogs and return a dictionary with relevant information
def parse_release(data):
    #Uses a list comprehension to parse the artists and return a string of all artists involved in the release
    artists_list = [artist['name'] for artist in data.get('artists', [])]
    artists = ', '.join(artists_list)

    images = data.get("images", [])
    cover_url = images[0].get("uri150") or images[0].get("uri") if images else None 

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
        'id': data.get('id', 'Unknown ID'),
        'cover_url': cover_url
    }

#A helper function that handles the GET requests to the Discogs API, including error handling and authentication
def _discogs_get(url, params=None):
    token = os.getenv("DISCOG_AUTH_TOKEN")
    if not token:
        print("Error: No Discogs token found. Run 'wax auth' first.")
        sys.exit(1)

    headers = {
        "Authorization": f"Discogs token={token}",
        "User-Agent": "wax-cli/0.1",
    }

    #Make the GET request to the Discogs API with the provided URL, headers, and parameters, handling any potential errors that may arise during the request. If the request is successful, return the JSON response from the API.
    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
    except requests.RequestException:
        print("Error: Could not reach Discogs. Check your internet connection.")
        sys.exit(1)
    #Handle the response from the Discogs API, checking for errors and returning the JSON data if the request was successful. 
    #If the request was not successful, print an error message and exit the program.
    if response.status_code == 401:
        print("Error: Invalid Discogs token. Run 'wax auth' to update it.")
        sys.exit(1)
    if response.status_code != 200:
        print(f"Error: Discogs API returned status {response.status_code}.")
        sys.exit(1)

    return response.json()

