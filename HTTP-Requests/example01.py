import requests

url = "https://api.ejemplo.com/data"
response = requests.get(url)

if response.status_code == 200:
    data = response.json() #Now the data is a dict o list in Python
else:
    print(f"Error HTTP: {response.status_code}")