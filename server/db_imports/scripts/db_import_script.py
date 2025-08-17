'''
Please ensure you install:
1 - "Psycopg", the most popular PostgreSQL database adapter for the Python programming language.
2 - "python-dotenv", reads key-value pairs from a .env file and can set them as environment variables.

Utilizing pip:
pip install pandas psycopg2-binary python-dotenv
'''
import os  
from dotenv import load_dotenv  
import pandas as pd  
import psycopg2
import json

# --- Load environment variables ---
load_dotenv('../../.env')

# --- CONFIGURATION ---
CSV_FILE = '../aac_shelter_outcomes.csv'
DB_PARAMS = {  
    'host': os.getenv('DB_HOST'),  
    'port': int(os.getenv('DB_PORT', 5432)),  
    'dbname': os.getenv('DB_NAME'),  
    'user': os.getenv('DB_USER'),  
    'password': os.getenv('DB_PASSWORD')  
}

# --- CONNECT TO POSTGRES ---
conn = psycopg2.connect(**DB_PARAMS)
cur = conn.cursor()

# --- READ CSV ---
df = pd.read_csv(CSV_FILE)

# --- UTILITY FUNCTIONS ---
def get_or_create(table, column, value):
    if pd.isnull(value):
        return None
    cur.execute(f"SELECT id FROM {table} WHERE {column} = %s", (value,))
    result = cur.fetchone()
    if result:
        return result[0]
    cur.execute(f"INSERT INTO {table} ({column}) VALUES (%s) RETURNING id", (value,))
    conn.commit()
    return cur.fetchone()[0]

# --- POPULATE LOOKUP TABLES ---
lookup_tables = {
    'animal_types': ('animal_type', 'type'),
    'breeds': ('breed', 'breed'),
    'colors': ('color', 'color'),
    'sexes': ('sex_upon_outcome', 'sex'),
    'outcome_types': ('outcome_type', 'type'),
    'outcome_subtypes': ('outcome_subtype', 'subtype')
}

lookup_ids = {table: {} for table in lookup_tables}

for table, (csv_col, table_col) in lookup_tables.items():
    unique_vals = df[csv_col].dropna().unique()
    for val in unique_vals:
        lookup_ids[table][val] = get_or_create(table, table_col, val)

# --- POPULATE ANIMALS TABLE ---
animal_id_map = {}
for _, row in df.iterrows():
    animal_id = row['animal_id']
    if animal_id in animal_id_map:
        continue  # Already inserted in this run
    animal_type_id = lookup_ids['animal_types'].get(row['animal_type'])
    breed_id = lookup_ids['breeds'].get(row['breed'])
    color_id = lookup_ids['colors'].get(row['color'])
    sex_id = lookup_ids['sexes'].get(row['sex_upon_outcome'])
    name = row['name'] if pd.notnull(row['name']) else None
    dob = row['date_of_birth'] if pd.notnull(row['date_of_birth']) else None
    cur.execute("""
        INSERT INTO animals (animal_id, name, date_of_birth, animal_type_id, breed_id, color_id, sex_id)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (animal_id) DO NOTHING
        RETURNING id
    """, (animal_id, name, dob, animal_type_id, breed_id, color_id, sex_id))
    conn.commit()
    result = cur.fetchone()
    if result:
        animal_id_map[animal_id] = result[0]
    else:
        cur.execute("SELECT id FROM animals WHERE animal_id = %s", (animal_id,))
        animal_id_map[animal_id] = cur.fetchone()[0]

# --- POPULATE OUTCOMES TABLE ---
for _, row in df.iterrows():
    animal_db_id = animal_id_map[row['animal_id']]
    outcome_type_id = lookup_ids['outcome_types'].get(row['outcome_type'])
    outcome_subtype_id = lookup_ids['outcome_subtypes'].get(row['outcome_subtype'])
    dt = row['datetime'] if pd.notnull(row['datetime']) else None
    age = row['age_upon_outcome'] if pd.notnull(row['age_upon_outcome']) else None
    age_weeks = float(row['age_upon_outcome_in_weeks']) if pd.notnull(row['age_upon_outcome_in_weeks']) else None
    # JSONB location
    if pd.notnull(row['location_lat']) and pd.notnull(row['location_long']):
        location = json.dumps({
            "latitude": float(row['location_lat']),
            "longitude": float(row['location_long'])
        })
    else:
        location = None
    cur.execute("""
        INSERT INTO outcomes (
            animal_id, outcome_type_id, outcome_subtype_id, datetime,
            age_upon_outcome, age_upon_outcome_in_weeks, location
        ) VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (animal_db_id, outcome_type_id, outcome_subtype_id, dt, age, age_weeks, location))
    conn.commit()

cur.close()
conn.close()
print("Migration complete!")