import time
from main import main
from utils.logger import get_logger

logger = get_logger("worker")

if __name__ == "__main__":
    while True:
        logger.info(">>> Running scraper cycle...")
        try:
            main()
        except Exception as e:
            logger.error(f"[WORKER ERROR] {e}")

        logger.info(">>> Sleeping for 30 minutes...")
        time.sleep(1800)
