import schedule
import time
from scraper import scrape_brand
from excel_handler import write_to_excel
from logger_setup import setup_logging
from config import BRANDS, SCHEDULE_TIME

def job():
    """The main job to be scheduled."""
    setup_logging()
    for brand in BRANDS:
        data = scrape_brand(brand)
        write_to_excel(data, brand)

if __name__ == '__main__':
    # Run the job immediately for the first time
    job()

    # Schedule the job to run daily at the specified time
    schedule.every().day.at(SCHEDULE_TIME).do(job)

    while True:
        schedule.run_pending()
        time.sleep(1)
