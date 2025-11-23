from scraper.halooglasi import HaloOglasiScraper
from db.database import Database
from utils.logger import get_logger


def main():
    logger = get_logger("apartments_scraper")
    logger.info("Starting scraper...")

    url = "https://www.halooglasi.com/nekretnine/izdavanje-stanova/beograd?cena_d_to=900&cena_d_unit=4&kvadratura_d_from=45&kvadratura_d_unit=1"

    scraper = HaloOglasiScraper(url=url, logger=logger)
    db = Database("data/apartments.db")

    listings = scraper.run()
    logger.info(f"Scraped {len(listings)} listings")

    new_listings = db.insert_new_listings(listings)
    logger.info(f"New listings inserted: {len(new_listings)}")

    db.close()
    logger.info("Finished.")


if __name__ == "__main__":
    main()
