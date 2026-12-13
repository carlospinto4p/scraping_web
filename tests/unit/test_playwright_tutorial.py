"""Unit tests for the helpers in `scripts/playwright_tutorial.py`.

The browser is the system boundary, so these use a small stand-in
page that returns what the page's JavaScript would have returned.
`tests/integration/` runs the same helpers against real Chromium.
"""

import logging

import pytest

import playwright_tutorial as tutorial


class FakePage:
    """Returns preset results for `eval_on_selector_all`."""

    def __init__(self, results: dict[str, list]) -> None:
        self.results = results
        self.selectors: list[str] = []

    def eval_on_selector_all(self, selector: str, script: str) -> list:
        self.selectors.append(selector)
        return self.results[selector]


class FakeContext:
    def __init__(self, cookies: list[dict]) -> None:
        self._cookies = cookies

    def cookies(self) -> list[dict]:
        return self._cookies


@pytest.fixture
def info_logs(caplog):
    caplog.set_level(logging.INFO, logger=tutorial.logger.name)
    return caplog


# ── get_links Tests ────────────────────────────────────────────


def test_get_links_returns_every_link_beyond_limit(info_logs):
    links = [
        {"text": f"l{i}", "href": f"https://e.com/{i}"} for i in range(5)
    ]
    page = FakePage({"a[href]": links})

    assert tutorial.get_links(page, limit=2) == links


def test_get_links_logs_only_up_to_limit(info_logs):
    links = [
        {"text": f"l{i}", "href": f"https://e.com/{i}"} for i in range(5)
    ]
    page = FakePage({"a[href]": links})

    tutorial.get_links(page, limit=2)

    logged = [r.getMessage() for r in info_logs.records]
    assert [m for m in logged if m.startswith("    - ")] == [
        "    - l0: https://e.com/0",
        "    - l1: https://e.com/1",
    ]


def test_get_links_skips_links_without_text(info_logs):
    links = [
        {"text": "", "href": "https://e.com/icon"},
        {"text": "Inicio", "href": "https://e.com/"},
    ]
    page = FakePage({"a[href]": links})

    tutorial.get_links(page)

    logged = [r.getMessage() for r in info_logs.records]
    assert "    - Inicio: https://e.com/" in logged
    assert not any("e.com/icon" in m for m in logged)


def test_get_links_truncates_text_to_50_chars(info_logs):
    page = FakePage({"a[href]": [{"text": "x" * 80, "href": "h"}]})

    tutorial.get_links(page)

    assert f"    - {'x' * 50}: h" in [
        r.getMessage() for r in info_logs.records
    ]


# ── get_buttons Tests ──────────────────────────────────────────


def test_get_buttons_falls_back_to_aria_label_then_placeholder(info_logs):
    selector = "button, [role='button']"
    buttons = [
        {"text": "Enviar", "type": "submit", "ariaLabel": ""},
        {"text": "", "type": "button", "ariaLabel": "Cerrar"},
        {"text": "", "type": "", "ariaLabel": ""},
    ]
    page = FakePage({selector: buttons})

    assert tutorial.get_buttons(page) == buttons
    logged = [r.getMessage() for r in info_logs.records]
    assert logged[-3:] == [
        "    - Enviar",
        "    - Cerrar",
        "    - (sin texto)",
    ]


# ── get_headings Tests ─────────────────────────────────────────


def test_get_headings_skips_empty_headings_in_log(info_logs):
    page = FakePage({"h1, h2, h3, h4": ["Título", "", "Sección"]})

    assert tutorial.get_headings(page) == ["Título", "", "Sección"]
    logged = [r.getMessage() for r in info_logs.records]
    assert logged[-2:] == ["    - Título", "    - Sección"]


def test_get_headings_logs_nothing_when_page_has_none(info_logs):
    page = FakePage({"h1, h2, h3, h4": []})

    assert tutorial.get_headings(page) == []
    assert info_logs.records == []


# ── get_cookies Tests ──────────────────────────────────────────


def test_get_cookies_logs_value_cut_to_30_chars(info_logs):
    cookies = [{"name": "guest_id", "value": "v" * 40}]

    assert tutorial.get_cookies(FakeContext(cookies)) == cookies
    assert f"    - guest_id: {'v' * 30}..." in [
        r.getMessage() for r in info_logs.records
    ]
