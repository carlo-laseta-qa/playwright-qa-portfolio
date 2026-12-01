from playwright.sync_api import Page


class AlertsPage:
    def __init__(self, page: Page):
        self.page = page
        self.js_alert_button = page.get_by_role("button", name="Click for JS Alert")
        self.js_confirm_button = page.get_by_role("button", name="Click for JS Confirm")
        self.js_prompt_button = page.get_by_role("button", name="Click for JS Prompt")
        self.result_text = page.locator("#result")

    def navigate(self):
        self.page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    def _register_dialog_handler(
                                self,
                                accept: bool = True,
                                prompt_text: str | None = None,
                                expected_message: str | None = None):
        def handle_dialog(dialog):
            if expected_message is not None:
                assert dialog.message == expected_message
            if accept:
                if prompt_text is not None:
                    dialog.accept(prompt_text)
                else:
                    dialog.accept()
            else:
                dialog.dismiss()

        self.page.once("dialog", handle_dialog)

    def trigger_alert(self, accept: bool = True):
        self._register_dialog_handler(accept=accept)
        self.js_alert_button.click()

    def trigger_confirm(self, expected_message: str, accept: bool = True):
        self._register_dialog_handler(accept=accept, expected_message=expected_message)
        self.js_confirm_button.click()

    def trigger_prompt(self, prompt_text: str = "", accept: bool = True):
        self._register_dialog_handler(accept=accept, prompt_text=prompt_text)
        self.js_prompt_button.click()
