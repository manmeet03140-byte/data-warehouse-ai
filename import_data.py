import pandas as pd
from sqlalchemy import create_engine

print("Connecting to database...")
# Connect to your local XAMPP MySQL database
engine = create_engine("mysql+pymysql://root:@localhost/ecommerce_rag")

print("Loading the massive CSV file into memory...")
# read_csv loads the file. 'unicode_escape' helps bypass weird characters in real-world data
df = pd.read_csv('massive_data.csv', encoding='unicode_escape')

print(f"File loaded successfully! Found {len(df)} rows.")

# Clean the data slightly: Drop any rows that are completely blank
df.dropna(how='all', inplace=True)

print("Injecting data into MySQL in chunks of 2,000 rows...")
print("This might take a minute or two depending on file size...")

# This magical line creates a new table called 'global_sales' and dumps all the data into it safely
df.to_sql('global_sales', con=engine, if_exists='replace', index=False, chunksize=2000)

print("\nSuccess! The massive dataset is now live in your database.")