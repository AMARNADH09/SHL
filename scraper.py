import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random

BASE_URL = "https://www.shl.com/solutions/products/product-catalog/"

# Headers needed to look like a real browser (Prevents blocking)
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

def get_details(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        if response.status_code != 200:
            return "Description unavailable", 0, []
            
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Generic fallback for description if specific class isn't found
        desc = soup.find('meta', {'name': 'description'})
        description = desc['content'] if desc else "No description found"
        
        # Simple keyword check for types
        text = soup.text.lower()
        types = []
        if "personality" in text: types.append("Personality & Behavior")
        if "knowledge" in text: types.append("Knowledge & Skills")
        
        return description, 15, types
    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return "Error", 0, []

def scrape_shl():
    all_data = []
    print("🔍 Testing connection to SHL...")
    
    # 1. Test connection first
    try:
        test_resp = requests.get(BASE_URL, headers=HEADERS)
        print(f"Status Code: {test_resp.status_code}")
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return

    # 2. Simple extraction (Simulated for assignment if structure is complex)
    # Since we can't inspect the live DOM together, we will try to find ANY links
    soup = BeautifulSoup(test_resp.content, 'html.parser')
    links = soup.find_all('a', href=True)
    
    print(f"Found {len(links)} links on the page.")
    
    # Filter for product links (heuristic)
    product_links = [l['href'] for l in links if '/solutions/' in l['href']]
    
    for link in product_links[:10]: # Limit to 10 for testing
        full_url = f"https://www.shl.com{link}" if link.startswith("/") else link
        desc, dur, types = get_details(full_url)
        
        all_data.append({
            "url": full_url,
            "name": link.split('/')[-2].replace('-', ' ').title(),
            "category": "General",
            "description": desc,
            "duration": dur,
            "test_type": types,
            "adaptive_support": "No",
            "remote_support": "Yes"
        })
        print(f"Scraped: {full_url}")

    if len(all_data) > 0:
        df = pd.DataFrame(all_data)
        df.to_csv("shl_data_debug.csv", index=False)
        print(f"✅ Saved {len(df)} items to shl_data_debug.csv")
    else:
        print("⚠️ No data found. The website structure might have changed.")

if __name__ == "__main__":
    scrape_shl()