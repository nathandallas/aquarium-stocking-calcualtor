import requests
from bs4 import BeautifulSoup

url = "https://www.seriouslyfish.com/species/paracheirodon-innesi/"  # Neon Tetra page

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Try to find the common name and scientific name
common_name = soup.find("h1", class_="post-title")
scientific_name = soup.find("i")

print("Common Name:", common_name.text.strip() if common_name else "Not Found")
print(
    "Scientific Name:", scientific_name.text.strip() if scientific_name else "Not Found"
)
