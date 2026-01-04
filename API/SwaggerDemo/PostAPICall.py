# Create new resource in Server

import requests

head = {
    'Accept': 'text/plain',
    'Content-type': 'application/json'
}

payload = {
    "id": 20,
    "title": "Mohith",
    "dueDate": "2025-11-01T14:34:27.467Z",
    "completed": True
}


response = requests.post("https://fakerestapi.azurewebsites.net/api/v1/Activities", headers=head,json=payload)

print(response.status_code)
print(response.json())
data = response.json()

assert response.status_code == 200
assert data['id'] == 20