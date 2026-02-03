# Step 1: Import necessary libraries
import requests
from bs4 import BeautifulSoup
import pandas as pd
# from google.colab import files  # For downloading CSV in Colab

# -----------------------------
# USER INPUTS
# -----------------------------
url = 'https://www.starbucks.com/'  # <-- Replace with any website URL
keywords = ['menu', 'coffee', 'store', 'rewards', 'careers']  # <-- Replace with keywords you want to search

# Step 2: Fetch the webpage content
try:
    response = requests.get(url)
    response.raise_for_status()  # Will raise an HTTPError for bad responses
    html_content = response.text
    print("Successfully fetched the webpage content.")
except requests.exceptions.RequestException as e:
    print(f"Error fetching the webpage: {e}")
    html_content = None

# Step 3: Parse the HTML content
if html_content:
    soup = BeautifulSoup(html_content, 'html.parser')
    print("HTML content successfully parsed.")
else:
    soup = None

# Step 4: Extract text and links based on keywords
if soup:
    extracted_data = []

    # Search for text containing keywords
    for keyword in keywords:
        for element in soup.find_all(string=lambda text: text and keyword.lower() in text.lower()):
            extracted_data.append({
                'Type': 'Text',
                'Keyword': keyword,
                'Content': element.strip()
            })

    # Search for links containing keywords
    for link in soup.find_all('a', href=True):
        link_text = link.get_text().strip()
        link_href = link['href'].strip()
        for keyword in keywords:
            if keyword.lower() in link_text.lower() or keyword.lower() in link_href.lower():
                extracted_data.append({
                    'Type': 'Link',
                    'Keyword': keyword,
                    'Content': link_href
                })

    if extracted_data:
        print(f"Found {len(extracted_data)} items matching the keywords.")
        # Step 5: Save to CSV
        df = pd.DataFrame(extracted_data)
        csv_filename = 'website_scraped_data.csv'
        df.to_csv(csv_filename, index=False)
        print(f"Scraped data saved to '{csv_filename}'")

        # Step 6: Display data instead of downloading
        display(df.head())
    else:
        print("No matching data found for the given keywords.")
else:
    print("Cannot extract data as HTML content was not parsed.")