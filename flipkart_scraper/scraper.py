import time
import logging
import random
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup

# Configure logging
logger = logging.getLogger(__name__)

USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.1 Safari/605.1.15',
]

def get_random_user_agent():
    return random.choice(USER_AGENTS)

def get_page_html_with_selenium(url):
    chrome_options = Options()
    chrome_options.add_argument(f"user-agent={get_random_user_agent()}")
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    driver.get(url)

    # Wait for the page to load
    driver.implicitly_wait(10)

    html = driver.page_source
    driver.quit()
    return html

def scrape_brand(brand):
    """
    Scrapes washing machine data for a specific brand from Flipkart.

    Args:
        brand (str): The brand to search for.

    Returns:
        list: A list of dictionaries, where each dictionary represents a product.
    """
    products = []
    url = f'https://www.flipkart.com/search?q={brand}+washing+machine'

    try:
        html = get_page_html_with_selenium(url)
        soup = BeautifulSoup(html, 'html.parser')

        for item in soup.find_all('div', class_='tUxRFH'):
            product_name_element = item.find('div', class_='KzDlHZ')
            price_element = item.find('div', class_='Nx9bqj _4b5DiR')
            rating_element = item.find('div', class_='XQDdHH')
            reviews_element = item.find('span', class_='Wphh3N')
            url_element = item.find('a', class_='CGtC98')

            if all([product_name_element, price_element, rating_element, reviews_element, url_element]):
                product_name = product_name_element.text.strip()
                price = price_element.text.strip()
                rating = rating_element.text.strip()
                reviews = reviews_element.text.strip().split('&')[1].strip().split(' ')[0]
                product_url = "https://www.flipkart.com" + url_element['href']

                # Extract model from product name (this is a best guess and might need refinement)
                model = ''
                if '(' in product_name and ')' in product_name:
                    model = product_name[product_name.find('(')+1:product_name.find(')')]

                products.append({
                    'Product Name': product_name,
                    'Model': model,
                    'Brand': brand,
                    'Price': price,
                    'Ratings': rating,
                    'Number of Reviews': reviews,
                    'Product URL': product_url,
                })

        logger.info(f"Successfully scraped {len(products)} products for brand: {brand}")

    except Exception as e:
        logger.error(f"Error scraping data for {brand}: {e}")
        return []

    # Add a random delay to avoid getting blocked
    time.sleep(random.uniform(1, 3))

    return products

if __name__ == '__main__':
    # This is for testing purposes.
    from logger_setup import setup_logging
    setup_logging()

    test_brand = 'Samsung'
    scraped_data = scrape_brand(test_brand)

    if scraped_data:
        for product in scraped_data:
            print(product)
    else:
        print(f"No data scraped for {test_brand}")
