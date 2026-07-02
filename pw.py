from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch_persistent_context( user_data_dir="./chrome_user_profile"
    ,headless=False, slow_mo=500)  # Launch browser in non-headless mode with a slow motion of 50ms   
    page = browser.new_page()
    page.goto("https://chatgpt.com/")  # Navigate to the ChatGPT website
    page.wait_for_selector('xpath=//*[@id="prompt-textarea"]/p', timeout=10000)  # Wait for the search input to be visible
    page.locator('xpath=//*[@id="prompt-textarea"]/p').press_sequentially("Hii ChatGPT", delay=200)
    page.keyboard.press('Enter')

    page.wait_for_timeout(1000000)  # Wait for 10 seconds to see the results
    browser.close()


    
