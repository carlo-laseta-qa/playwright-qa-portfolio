from pathlib import Path
from playwright.sync_api import Page


class UploadPage:
    URL = "https://the-internet.herokuapp.com/upload"

    def __init__(self, page: Page):
        self.page = page
        self.file_input = page.locator("#file-upload")
        self.upload_button = page.locator("#file-submit")
        self.uploaded_files_text = page.locator("#uploaded-files")

    def navigate(self):
        self.page.goto(self.URL)

    def upload_file(self, file_path: Path):
        self.file_input.set_input_files(file_path)
        self.upload_button.click()
