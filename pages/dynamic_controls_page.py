from playwright.sync_api import Page


class DynamicControlsPage:
    URL = "https://the-internet.herokuapp.com/dynamic_controls"

    def __init__(self, page: Page):
        self.page = page
        self.checkbox = page.locator("#checkbox input[type='checkbox']")
        self.toggle_checkbox_btn = page.locator("#checkbox-example button")
        self.text_input = page.locator("#input-example input[type='text']")
        self.toggle_input_btn = page.locator("#input-example button")
        self.status_message = page.locator("#message")

    def navigate(self):
        self.page.goto(self.URL)

    def toggle_checkbox(self):
        self.toggle_checkbox_btn.click()

    def toggle_input(self):
        self.toggle_input_btn.click()
