import time
import requests
import config

domen = config.DOMEN
better_auth = config.TOKEN

amount = float(input("Amount of each transfer: "))

if config.PRESET_TRANSFER == False:
    recipient = input("Recipient: ")  
    quantity = int(input("Amount of transfers: "))
else:
    quantity = 1

PRESET=["aaa", "bbb", "ccc", "ddd", "eee", "fff", "ggg", "jjj", "jjjj", "ooo"]

BASE_URL = f"https://{domen}/api/transfer" 


COOKIES = {
    '__Secure-better-auth.session_token': better_auth,
}

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:148.0) Gecko/20100101 Firefox/148.0',
    'Accept': '*/*',
    'Accept-Language': 'en-US,en;q=0.9',
    'Referer': f'https://{domen}',
    'Content-Type': 'application/json',
    'Origin': f'https://{domen}',
    'Connection': 'keep-alive',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'DNT': '1',
    'Priority': 'u=0',
}

session = requests.Session()
session.cookies.update(COOKIES)
session.headers.update(HEADERS)

def transfer(rec):
    payload = {
        "amount": amount,
        "recipientUsername": rec,
        "type": "CASH"
    }

    r = session.post(BASE_URL, json=payload)
    r.raise_for_status()
    data = r.json()
    print(data)

if config.PRESET_TRANSFER == False:
    for counter in range(1, quantity + 1):
        transfer(recipient)
else:
    for presets in PRESET:
        transfer(presets)