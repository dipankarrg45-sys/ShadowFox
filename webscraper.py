import requests
from bs4 import BeautifulSoup

# Step 1: Send request to website
url = "https://google.com"
response = requests.get(url)

# Step 2: Parse HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Step 3: Extract data
headings = soup.find_all("h1")

# Step 4: Display extracted data
for heading in headings:
    print(heading.text)
