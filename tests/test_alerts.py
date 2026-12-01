import pytest
from playwright.sync_api import Page, expect
from pages.alerts_page import AlertsPage


@pytest.mark.smoke
def test_javascript_alerts(page: Page):
    alerts_page = AlertsPage(page)
    alerts_page.navigate()

    # 1. JS Alert
    alerts_page.trigger_alert(accept=True)
    expect(alerts_page.result_text).to_have_text("You successfully clicked an alert")

    # 2. JS Confirm (Dismiss)
    alerts_page.trigger_confirm(expected_message="I am a JS Confirm", accept=False)
    expect(alerts_page.result_text).to_have_text("You clicked: Cancel")

    # 3. JS Prompt (Accept with text)
    alerts_page.trigger_prompt(prompt_text="Alert Master", accept=True)
    expect(alerts_page.result_text).to_have_text("You entered: Alert Master")
