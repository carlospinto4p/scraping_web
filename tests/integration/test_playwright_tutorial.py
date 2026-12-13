"""Run the tutorial's helpers against real headless Chromium.

The page is a local HTML string, so no network is used. Skips when
Playwright's Chromium is not installed (`uv run playwright install
chromium`).
"""

import pytest
from playwright.sync_api import Error, sync_playwright

import playwright_tutorial as tutorial

pytestmark = pytest.mark.integration

HTML = """
<html><head><title>Prueba</title></head><body>
  <h1>Título</h1>
  <h2>Sección</h2>
  <a href="https://example.com/a">Enlace A</a>
  <a href="https://example.com/b"></a>
  <button type="submit">Enviar</button>
  <div role="button" aria-label="Cerrar"></div>
</body></html>
"""


@pytest.fixture(scope="module")
def page():
    with sync_playwright() as pw:
        try:
            browser = pw.chromium.launch()
        except Error as exc:
            pytest.skip(f"Chromium not available: {exc}")
        context = browser.new_context()
        page = context.new_page()
        page.set_content(HTML)
        yield page
        browser.close()


# ── Helpers Against a Real Page ────────────────────────────────


def test_get_links_reads_text_and_absolute_href(page):
    assert tutorial.get_links(page) == [
        {"text": "Enlace A", "href": "https://example.com/a"},
        {"text": "", "href": "https://example.com/b"},
    ]


def test_get_buttons_includes_role_button_elements(page):
    buttons = tutorial.get_buttons(page)

    assert [(b["text"], b["ariaLabel"]) for b in buttons] == [
        ("Enviar", ""),
        ("", "Cerrar"),
    ]


def test_get_headings_reads_h1_to_h4(page):
    assert tutorial.get_headings(page) == ["Título", "Sección"]


def test_get_screenshot_writes_png(page, tmp_path):
    path = tmp_path / "shot.png"

    tutorial.get_screenshot(page, str(path))

    assert path.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"
