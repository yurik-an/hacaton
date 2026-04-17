from playwright.sync_api import sync_playwright

def scrape_products():
    with sync_playwright() as p:
        # Launch browser
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        # Navigate to e-commerce site (REPLACE WITH ACTUAL URL)
        page.goto('https://example-ecommerce-site.com/products')
        
        # Wait for products to load
        page.wait_for_selector('.product-item')
        
        # Extract product information
        products = page.evaluate('''() => {
            const productElements = document.querySelectorAll('.product-item');
            return Array.from(productElements).map(element => {
                return {
                    title: element.querySelector('.product-title')?.innerText.trim() || '',
                    price: element.querySelector('.product-price')?.innerText.trim() || '',
                    imageUrl: element.querySelector('.product-image img')?.getAttribute('src') || '',
                    rating: element.querySelector('.product-rating')?.innerText.trim() || ''
                };
            });
        }''')
        
        # Print results
        print('Scraped Products:', products)
        
        # Close browser
        browser.close()

if __name__ == '__main__':
    scrape_products()