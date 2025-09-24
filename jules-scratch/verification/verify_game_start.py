from playwright.sync_api import sync_playwright, expect

def run_verification():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        try:
            # Navigate to the game page
            page.goto("http://127.0.0.1:9000")

            # Expect the "Start New Game" button to be visible
            start_button = page.get_by_role("button", name="Start New Game")
            expect(start_button).to_be_visible()

            # Click the start button
            start_button.click()

            # Wait for the game state to update and player info to be visible
            players_list = page.locator("#players-list .player")
            expect(players_list).to_have_count(2, timeout=5000)

            # Expect the hand to have cards
            player_hand = page.locator("#player-hand .card")
            expect(player_hand).to_have_count(5)

            # Take a screenshot of the game board
            page.screenshot(path="jules-scratch/verification/verification.png")
            print("Screenshot taken successfully.")

        except Exception as e:
            print(f"An error occurred during verification: {e}")
            # Take a screenshot anyway for debugging
            page.screenshot(path="jules-scratch/verification/error.png")

        finally:
            browser.close()

if __name__ == "__main__":
    run_verification()
