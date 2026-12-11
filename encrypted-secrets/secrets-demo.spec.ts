import {expect, test} from "@playwright/test";

// Demo check: logs in with credentials that live only in the encrypted config.
// The spec holds no secret. If the config was not decrypted with the right key, the run fails
// before this test starts; if the secrets were missing, the first assertion says so.
test("login with secrets from the encrypted config", async ({page}) => {
    const username = process.env.DEMO_USERNAME;
    const password = process.env.DEMO_PASSWORD;
    expect(username, "DEMO_USERNAME should come from the decrypted config").toBeTruthy();
    expect(password, "DEMO_PASSWORD should come from the decrypted config").toBeTruthy();

    await page.goto("/login"); // baseURL comes from the config
    await page.fill("#username", username!);
    await page.fill("#password", password!); // redacted to ***** in trace-model.json
    await page.click("button[type=submit]");

    await expect(page.locator("#flash")).toContainText("You logged into a secure area!");
    await expect(page).toHaveURL(/\/secure$/);

    await page.click("a[href='/logout']");
    await expect(page.locator("#flash")).toContainText("You logged out of the secure area!");
});
