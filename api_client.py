import requests

def fetch_bundesliga_data(api_key):
    url = "https://api.football-data.org/v4/competitions/BL1/standings"
    headers = {'X-Auth-Token': api_key}
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()