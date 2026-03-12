import requests

def fetch_accepted_currencies(api_url, api_key=None):
    params = {}
    if api_key:
        params['access_key'] = api_key
    try:
        response = requests.get(f"{api_url}/list", params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        if data.get('success') and 'currencies' in data:
            return set(data['currencies'].keys())
    except Exception:
        pass
    return set()
