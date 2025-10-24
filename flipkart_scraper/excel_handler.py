import pandas as pd
from datetime import datetime
import os

def write_to_excel(data, brand):
    """
    Writes the scraped data to an Excel file.

    Args:
        data (list): A list of dictionaries, where each dictionary represents a product.
        brand (str): The brand of the products.
    """
    if not data:
        return

    df = pd.DataFrame(data)
    date_str = datetime.now().strftime('%Y-%m-%d')

    # Add a date column to the DataFrame
    df['Date'] = date_str

    filename = 'Flipkart_WashingMachines.xlsx'

    if os.path.exists(filename):
        # If the file exists, open it in append mode
        with pd.ExcelWriter(filename, engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
            # Check if the sheet for the brand already exists
            if brand in writer.book.sheetnames:
                # Read the existing data from the sheet
                existing_df = pd.read_excel(filename, sheet_name=brand)
                # Concatenate the new data with the existing data
                updated_df = pd.concat([existing_df, df], ignore_index=True)
                # Write the updated DataFrame to the sheet
                updated_df.to_excel(writer, sheet_name=brand, index=False)
            else:
                # If the sheet doesn't exist, create a new one
                df.to_excel(writer, sheet_name=brand, index=False)
    else:
        # If the file doesn't exist, create a new one
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name=brand, index=False)

if __name__ == '__main__':
    # This is for testing purposes.
    # You would typically call this from main.py
    sample_data = [
        {
            'Product Name': 'Samsung 7 kg 5 star, Ecobubble, Digital Inverter, Fully Automatic Top Load Washing Machine Grey',
            'Model': 'Ecobubble',
            'Brand': 'Samsung',
            'Price': '₹16,990',
            'Ratings': '4.3',
            'Number of Reviews': '1,00,763',
            'Product URL': 'https://www.flipkart.com/samsung-7-kg-5-star-ecobubble-digital-inverter-fully-automatic-top-load-washing-machine-grey/p/itmfad620b791ea9'
        }
    ]
    write_to_excel(sample_data, 'Samsung')
    print("Data written to Flipkart_WashingMachines.xlsx")
