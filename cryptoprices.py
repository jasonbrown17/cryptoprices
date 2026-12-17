#!/usr/bin/python3

import json
import requests

def main():
    resp = requests.get('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd')
    print(json.dumps(resp.json(), indent=4))

    if resp.status_code == 429:
        print('API endpoint is not available')
        return None

    resp.raise_for_status()
    return resp.json()

if __name__ == '__main__':
    main()