# scraper/halooglasi.py
from urllib.parse import urljoin, urlparse
import re
from typing import List, Dict

from bs4 import BeautifulSoup
from scraper.base_scraper import BaseScraper


class HaloOglasiScraper(BaseScraper):
    """
    Scraper for Halo Oglasi - rental apartments.

    It expects to receive a search URL (with your filters already applied),
    loads it via Playwright, and parses individual listings from the
    #ad-list-2 container.
    """

    def __init__(self, url, logger):
        super().__init__(url, logger)


    def parse_listings(self, html: str) -> List[Dict]:
        """
        Parse rendered HTML and extract apartment listings.

        Strategy:
        - Find <div id="ad-list-2">, which contains the result list.
        - Inside it, each <div class="col-md-12 ..."> is one listing (or banner).
        - Skip banner blocks and only keep ones that contain a link to
          /nekretnine/izdavanje-stanova/.../<numeric_id>
        """
        soup = BeautifulSoup(html, "html.parser")
        listings: List[Dict] = []

        root = soup.find("div", id="ad-list-2")
        if not root:
            self.logger.error("Could not find #ad-list-2 container in HTML.")
            return listings

        blocks = soup.select("div.product-item.product-list-item")

        listings = []
        seen_ids = set()

        for block in blocks:

            # SKIP banner blocks that don't have data-id
            ad_id = block.get("data-id")
            if not ad_id:
                continue  # this is banner

            if ad_id in seen_ids:
                continue
            seen_ids.add(ad_id)

            # title
            title_el = block.select_one("h3.product-title a")
            title = title_el.get_text(strip=True) if title_el else None

            # url
            url = "https://www.halooglasi.com" + title_el["href"] if title_el else None

            # price
            price_el = block.select_one(".central-feature span[data-value]")
            price = price_el["data-value"] if price_el else None

            # location (first li from subtitle-places)
            location_el = block.select_one("ul.subtitle-places li:nth-of-type(3)")
            location = location_el.get_text(strip=True) if location_el else None

            # size (first product-feature)
            size_el = block.select("ul.product-features li div.value-wrapper")
            size = size_el[0].get_text(strip=True) if size_el else None

            listings.append({
                "source": "halooglasi",
                "external_id": ad_id,
                "title": title,
                "url": url,
                "price": price,
                "location": location,
            })

        return listings

    @staticmethod
    def _extract_external_id(full_url: str):
        """
        Extract numeric listing ID from a Halo Oglasi URL.

        Example:
        /nekretnine/izdavanje-stanova/.../5425646356773?kid=3
        -> '5425646356773'
        """
        parsed = urlparse(full_url)
        path = parsed.path.rstrip("/")
        last_segment = path.split("/")[-1]

        if re.fullmatch(r"\d+", last_segment):
            return last_segment

        return None
