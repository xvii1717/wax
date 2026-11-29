import os
import requests
from dotenv import load_dotenv

# Load the environment variable from the .env file
load_dotenv()
api_key = os.getenv("DISCOG_AUTH_TOKEN")

url="https://api.discogs.com/database/search"

# A function that accesses the Discogs API to find viable album matches. Returns releases that match the given parameter
# @Param query : the artist or album to be searched on Discogs
def search_releases(query):
    # Sets up the standardized headers for Discogs API calls
    headers= {
        "User-Agent": "Wax/1.0",
        "Authorization": f"Discogs token={api_key}"
    }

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