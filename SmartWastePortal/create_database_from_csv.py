import sqlite3
import pandas as pd

# === STEP 1: CONNECT TO SQLITE ===
db = sqlite3.connect("smart_waste.db")  # SQLite database file
cursor = db.cursor()
print("✅ Connected to SQLite database 'smart_waste.db'.")

# === STEP 2: CREATE TABLES ===
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE,
    password TEXT,
    city TEXT
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS waste_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    city_district TEXT,
    waste_type TEXT,
    waste_generated REAL,
    recycling_rate REAL,
    population_density REAL,
    municipal_efficiency REAL,
    disposal_method TEXT,
    cost_of_waste_management REAL,
    awareness_campaigns INTEGER,
    landfill_name TEXT,
    landfill_location TEXT,
    landfill_capacity REAL,
    year INTEGER,
    waste_per_capita REAL,
    recycling_efficiency_index REAL,
    overload_risk REAL,
    cost_per_efficiency REAL,
    predicted_recycling_rate REAL
);
""")
print("✅ Tables 'users' and 'waste_data' created.")

file_path = r"C:\Users\ritik\OneDrive\Desktop\SmartWastePortal\SmartWastePortal\waste_management_for_tableau.csv"
df = pd.read_csv(file_path)

# Optional: print(df.columns) to check CSV headers
# print(df.columns)

# === STEP 4: INSERT DATA ===
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO waste_data (
            city_district, waste_type, waste_generated, recycling_rate,
            population_density, municipal_efficiency, disposal_method,
            cost_of_waste_management, awareness_campaigns, landfill_name,
            landfill_location, landfill_capacity, year, waste_per_capita,
            recycling_efficiency_index, overload_risk, cost_per_efficiency,
            predicted_recycling_rate
        ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    """, (
        row['city/district'], row['waste_type'], row['waste_generated_(tons/day)'],
        row['recycling_rate_(%)'], row['population_density_(people/km²)'],
        row['municipal_efficiency_score_(1_10)'], row['disposal_method'],
        row['cost_of_waste_management_(₹/ton)'], row['awareness_campaigns_count'],
        row['landfill_name'], row['landfill_location_(lat,_long)'],
        row['landfill_capacity_(tons)'], row['year'], row['waste_per_capita'],
        row['recycling_efficiency_index'], row['overload_risk'],
        row['cost_per_efficiency_unit'], row['predicted_recycling_rate']
    ))

db.commit()
cursor.close()
db.close()
print("✅ Data successfully inserted into SQLite!")
