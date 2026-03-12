import requests

def ping_api(api_url):
    try:
        ping_response = requests.get(f'{api_url}/latest', timeout=3)
        if ping_response.status_code == 200:
            return "API Online"
        else:
            return "API Down"
    except Exception:
        return "API Down"
