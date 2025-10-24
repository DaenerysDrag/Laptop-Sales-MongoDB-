# Flipkart Washing Machine Scraper

This project is a Python automation script that extracts washing machine data for the brands Samsung, LG, Whirlpool, and Haier from Flipkart and automatically updates the results in an Excel sheet every day at 8:00 AM.

## Features

- Scrapes product data for multiple brands from Flipkart.
- Extracts Product Name, Model, Brand, Price, Ratings, Number of Reviews, and Product URL.
- Saves the data in an Excel file with separate sheets for each brand.
- Updates the Excel file with new data daily, adding a new dated column.
- Includes safeguards to avoid getting blocked, such as user-agent rotation and random delays.
- Provides logging for each run.
- Modular code with separate functions for scraping, Excel handling, and logging.

## Folder Structure

```
flipkart_scraper/
├── main.py
├── scraper.py
├── excel_handler.py
├── config.py
├── logger_setup.py
├── requirements.txt
└── README.md
```

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <repository_url>
   ```

2. **Install the required Python libraries:**
   ```bash
   pip install -r requirements.txt
   ```

## How to Run the Script

To run the scraper manually, execute the `main.py` script:

```bash
python main.py
```

The script will run immediately and then schedule itself to run every day at 8:00 AM.

## Scheduling the Script

### Windows (Task Scheduler)

1. Open the Task Scheduler.
2. Click on "Create Basic Task...".
3. Give the task a name and description.
4. Set the trigger to "Daily" and the start time to 8:00:00 AM.
5. Set the action to "Start a program".
6. For the "Program/script", browse to your Python executable (e.g., `C:\Python39\python.exe`).
7. In the "Add arguments (optional)" field, enter the full path to your `main.py` script.
8. In the "Start in (optional)" field, enter the full path to your project directory.

### Cloud Options

- **PythonAnywhere:** You can upload your script to PythonAnywhere and set up a scheduled task to run it daily.
- **GitHub Actions:** You can use a GitHub Actions workflow with a schedule trigger to run your script on a virtual machine.

## Logging

The script logs its activity to a file named `scraper.log`. This file will contain information about each run, including the date/time, the brand being processed, and whether the scrape was successful or not.
