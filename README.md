ApartmentScraper is a lightweight Python tool that uses Playwright to fetch HaloOglasi rental listings, parses them with BeautifulSoup, and stores them in SQLite. It detects new listings on each run, making it ideal for periodic checks or notifications.

Docker

Build the image:

docker build -t apartment-scraper .


Run the scraper:

docker run --rm \
  -v $(pwd)/apartments.db:/app/apartments.db \
  apartment-scraper

Usage

Local run:

pip install -r requirements.txt
python main.py


Schedule periodic runs (cron/systemd/Docker scheduler) to automatically detect new listings.

TODO

Telegram notifications for newly detected listings

Multi-URL support (monitor multiple search pages)

Support for additional real-estate sites
