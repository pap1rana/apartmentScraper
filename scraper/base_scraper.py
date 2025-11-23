from typing import List, Dict
from playwright.sync_api import sync_playwright


class BaseScraper:
    """
    Base class for scrapers that use Playwright to render pages.

    Responsibilities:
    - Launch Chromium via Playwright
    - Navigate to a given URL
    - Wait until network is idle
    - Fetch final rendered HTML
    - Pass HTML to child class for parsing

    Child classes must implement:
        parse_listings(html: str) -> List[Dict]
    """

    def __init__(self, url: str, logger):
        """
        :param url:    URL to load (usually a search results page)
        :param logger: Python logger instance
        :param source: Short identifier for the site (e.g. "halooglasi")
        """
        self.url = url
        self.logger = logger

    def run(self) -> List[Dict]:
        """
        Main entry point for the scraper.

        Workflow:
        - open headless Chromium
        - navigate to target URL
        - wait until network is idle
        - get page content
        - close browser
        - delegate HTML parsing to parse_listings()
        """
        self.logger.info(f"Loading URL: {self.url}")

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            # You can tweak timeout / wait_until if needed
            page.goto(self.url, timeout=120_000, wait_until="networkidle")

            html = page.content()
            browser.close()

        listings = self.parse_listings(html)
        self.logger.info(f"Scraper returned {len(listings)} listings (raw).")
        return listings

    def parse_listings(self, html: str) -> List[Dict]:
        """
        Must be implemented by child classes.

        :param html: fully rendered HTML of the page
        :return: list of dicts representing listings
        """
        raise NotImplementedError("Child scraper must implement parse_listings().")
