# Python (pytest) variant of secrets-demo.spec.ts.
#
# pytest checks cannot use the encrypted Environment File: the runner only applies it to Playwright
# Test collections. Here the secrets come from the check's Environment Variables field instead,
# for example:
#
#   DEMO_USERNAME=tomsmith,DEMO_PASSWORD=SuperSecretPassword!
#
# That field is plain text in the check settings - this is NOT encryption. A variable whose name
# reads as a credential (contains PASS, SECRET, TOKEN, ...) is masked in the published results.
import os
import re

from playwright.sync_api import Page, expect

BASE_URL = os.environ.get("DEMO_BASE_URL", "https://the-internet.herokuapp.com")


def test_login_with_secrets_from_env_vars(page: Page):
    username = os.environ.get("DEMO_USERNAME")
    password = os.environ.get("DEMO_PASSWORD")
    assert username, "DEMO_USERNAME should be set in the check's Environment Variables"
    assert password, "DEMO_PASSWORD should be set in the check's Environment Variables"

    page.goto(f"{BASE_URL}/login")
    page.fill("#username", username)
    page.fill("#password", password)  # masked in results
    page.click("button[type=submit]")

    expect(page.locator("#flash")).to_contain_text("You logged into a secure area!")
    expect(page).to_have_url(re.compile(r"/secure$"))

    page.click("a[href='/logout']")
    expect(page.locator("#flash")).to_contain_text("You logged out of the secure area!")
