#!/usr/bin/python3

import requests


def main():

    resp = requests.get('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,ripple&vs_currencies=usd', timeout=(3.05, 10), headers={'Accept': 'application/json'})

    resp.raise_for_status()

    data = resp.json()

    print('Bitcoin:', data['bitcoin']['usd'] if 'bitcoin' in data else 'N/A')
    print('Ethereum:', data['ethereum']['usd'] if 'ethereum' in data else 'N/A')
    print('XRP:', data['ripple']['usd'] if 'ripple' in data else 'N/A')
    return data


if __name__ == '__main__':
    main()
