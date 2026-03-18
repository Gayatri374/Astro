from playwright.sync_api import Playwright, sync_playwright, expect

def run(playwright: Playwright) -> None:
    # Launch the browser in headed mode to see the actions visually
    # Added slow_mo=1000 to slow down actions by 1 second each
    browser = playwright.chromium.launch(headless=False, slow_mo=1000)
    context = browser.new_context()
    page = context.new_page()

    # Navigate to the target application
    page.goto("http://localhost:5173/")

    # 1. Click on "Custom Segments"
    page.get_by_text("Custom Segments", exact=True).first.click()

    # 2. Click on "New Custom Segment"
    page.get_by_role("button", name="New Custom Segment").click()

    # 3. Enter the Custom segment name as "Dummy1"
    # Assuming there's a text input for the name. We use get_by_role("textbox") 
    # as a generic locator. If there are multiple textboxes, you might need to use 
    # page.get_by_placeholder("Segment Name") or a specific selector.
    name_input = page.get_by_role("textbox").first
    name_input.fill("Dummy1")

    # 4. Click on "Create"
    page.get_by_role("button", name="Create").click()

    # Wait for a few seconds to visually confirm the action before closing
    page.wait_for_timeout(3000)

    # ---------------------
    context.close()
    browser.close()

with sync_playwright() as playwright:
    run(playwright)
