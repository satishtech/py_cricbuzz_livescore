from playwright.sync_api import sync_playwright

print("=" * 50)
print("Cricbuzz Live Score Screenshot Bot")
print("=" * 50)

with sync_playwright() as p:

    print("\nStep 1 : Launching Chrome Browser...")

    browser = p.chromium.launch(
        headless=False
    )

    page = browser.new_page()

    print("Browser Opened Successfully.")

    print("\nStep 2 : Opening Cricbuzz Live Scores...")

    page.goto("https://www.cricbuzz.com/cricket-match/live-scores")

    print("Waiting for page to load...")

    # page.wait_for_load_state("networkidle") - Not working in cricbuzz.com, so using wait_for_timeout() instead.
    page.wait_for_timeout(5000)

    print("\nStep 3 : Finding Live Score Section...")

    # locate tag main with class "min-h-container" to get the Live score container section
    score_section = page.locator("main.min-h-container")

    print("Live Score Section Found.")

    print("\nStep 4 : Taking Screenshot...")

    score_section.screenshot(path="cricbuzz_score.png")

    print("Screenshot Saved Successfully.")

    print("\nStep 5 : Closing Browser...")

    browser.close()

print("\nCompleted Successfully.")