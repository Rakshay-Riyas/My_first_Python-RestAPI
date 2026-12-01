import requests
import json

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

print(response.status_code)
print(json.dumps(response.json(), indent=4))