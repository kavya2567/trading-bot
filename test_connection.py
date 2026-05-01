import requests

url = "https://testnet.binancefuture.com/fapi/v1/ping"

response = requests.get(url)

print(response.json())