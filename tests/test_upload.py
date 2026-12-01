from pathlib import Path
from playwright.sync_api import Page, expect
from pages.upload_page import UploadPage


def test_file_upload(page: Page, tmp_path: Path):
    sample_file = tmp_path / "qa_sample_report.txt"
    sample_file.write_text("Automated QA test artifact", encoding="utf-8")

    upload_page = UploadPage(page)
    upload_page.navigate()

    upload_page.upload_file(sample_file)
    expect(upload_page.uploaded_files_text).to_have_text("qa_sample_report.txt")
