const { chromium } = require('playwright');

(async () => {
  // Launch browser
  const browser = await chromium.launch({ headless: false });
  const page = await browser.newPage();
  
  // Navigate to e-commerce site (REPLACE WITH ACTUAL URL)
  await page.goto('https://example-ecommerce-site.com/products');
  
  // Wait for products to load
  await page.waitForSelector('.product-item');
  
  // Extract product information
  const products = await page.evaluate(() => {
    const productElements = document.querySelectorAll('.product-item');
    return Array.from(productElements).map(element => {
      return {
        title: element.querySelector('.product-title')?.innerText.trim() || '',
        price: element.querySelector('.product-price')?.innerText.trim() || '',
        imageUrl: element.querySelector('.product-image img')?.getAttribute('src') || '',
        rating: element.querySelector('.product-rating')?.innerText.trim() || ''
      };
    });
  });
  
  // Log results
  console.log('Scraped Products:', products);
  
  // Close browser
  await browser.close();
})();