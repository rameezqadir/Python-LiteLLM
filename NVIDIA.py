import os
import requests

api_key = os.getenv("NVIDIA_API_KEY")
url = "https://api.nvidia.com/v1/models"

headers = {"Authorization": f"Bearer {api_key}"}
response = requests.get(url, headers=headers)

print(response.json())
