from bs4 import BeautifulSoup
import requests
def scrape_website(url):
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
        }
       
        response = requests.get(url, headers=headers)
        response.raise_for_status()      
        soup = BeautifulSoup(response.text, 'html.parser')
        print(f"\nScraping Results for: {url}")
        print("=" * 50)        
        print("\n[Page Title]:")
        title = soup.title.string if soup.title else "No title found"
        print(title.strip())      
        print("\n[Main Headings (H1)]: ")
        h1_tags = soup.find_all('h1')
        if h1_tags:
            for idx, h1 in enumerate(h1_tags, 1):
                print(f"{idx}. {h1.get_text(strip=True)}")
        else:
            print("No H1 headings found.")        
        print("\n[Sample Links]:")
        links = soup.find_all('a', href=True)
        if links:
            for idx, link in enumerate(links[:5], 1):
                print(f"{idx}. {link.get_text(strip=True)} -> {link['href']}")
        else:
            print("No links found.")         
    except requests.exceptions.RequestException as e:
        print(f"Network or HTTP error occurred: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
if __name__ == "__main__":
    target_url = "https://www.youtube.com/watch?v=Jgd71pbGq2M&list=RDJgd71pbGq2M&start_radio=1"
    scrape_website(target_url)