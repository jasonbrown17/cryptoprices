#!/usr/bin/python3

import json
import requests

def main():
    resp = requests.get('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd')
    print(json.dumps(resp.json(), indent=4))

if '__name__' == main():
    main()