#!/usr/bin/python3

import json
import requests


def main():

    resp = requests.get('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd', timeout=(3.05, 10), headers={'Accept': 'application/json'})
    resp.raise_for_status()

    if resp.status_code == 429:
        print('API endpoint is not available')
        return None

    data = resp.json()
    formatted_data = json.dumps(data, indent=4, sort_keys=True)
    print(formatted_data)


    return resp.json()


if __name__ == '__main__':
    main()
