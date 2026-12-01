from playwright.sync_api import Page, expect
from pages.dynamic_controls_page import DynamicControlsPage


def test_remove_and_add_checkbox(page: Page):
    dynamic_page = DynamicControlsPage(page)
    dynamic_page.navigate()

    expect(dynamic_page.checkbox).to_be_visible()
    dynamic_page.toggle_checkbox()
    expect(dynamic_page.checkbox).to_be_hidden()
    expect(dynamic_page.status_message).to_have_text("It's gone!")

    dynamic_page.toggle_checkbox()
    expect(dynamic_page.checkbox).to_be_visible()
    expect(dynamic_page.status_message).to_have_text("It's back!")


def test_enable_and_disable_input(page: Page):
    dynamic_page = DynamicControlsPage(page)
    dynamic_page.navigate()

    expect(dynamic_page.text_input).to_be_disabled()
    dynamic_page.toggle_input()
    expect(dynamic_page.text_input).to_be_enabled()
    expect(dynamic_page.status_message).to_have_text("It's enabled!")

    dynamic_page.text_input.fill("Playwright async test")
    expect(dynamic_page.text_input).to_have_value("Playwright async test")
