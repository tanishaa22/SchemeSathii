"""
Script to generate 100 genuine Indian government welfare schemes across all key categories,
update nlp-service/data/schemes.csv, and generate an SQL script executed via mysql.exe.
"""

import os
import sys
import subprocess
import pandas as pd

# Import SCHEMES_100 list from current scratch script
from populate_100_schemes import SCHEMES_100

def update_csv():
    csv_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "nlp-service", "data", "schemes.csv"))
    print(f"Writing 100 schemes to CSV: {csv_path}")
    df = pd.DataFrame(SCHEMES_100)
    df.to_csv(csv_path, index=False, encoding="utf-8")
    print(f"Successfully saved {len(df)} schemes to {csv_path}")
    return df

def escape_sql(val):
    if val is None:
        return "NULL"
    s = str(val).replace("\\", "\\\\").replace("'", "''")
    return f"'{s}'"

def update_mysql(df):
    sql_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "insert_100_schemes.sql"))
    print(f"Generating SQL file: {sql_path}")
    
    with open(sql_path, "w", encoding="utf-8") as f:
        f.write("USE schemesaathi_db;\n")
        f.write("SET FOREIGN_KEY_CHECKS = 0;\n")
        f.write("TRUNCATE TABLE schemes;\n")
        f.write("SET FOREIGN_KEY_CHECKS = 1;\n\n")
        
        for _, row in df.iterrows():
            id_val = int(row["id"])
            name = escape_sql(row["scheme_name"])
            desc = escape_sql(row["description"])
            benefits = escape_sql(row["benefits"])
            elig = escape_sql(row["eligibility_criteria"])
            cat = escape_sql(row["category"])
            ben = escape_sql(row["beneficiary_group"])
            state = escape_sql(row["state"])
            app_proc = escape_sql(row["application_procedure"])
            website = escape_sql(row["official_website"])
            
            sql = f"""INSERT INTO schemes (id, scheme_name, description, benefits, eligibility_criteria, category, beneficiary_group, state, application_procedure, official_website, created_at, updated_at) VALUES ({id_val}, {name}, {desc}, {benefits}, {elig}, {cat}, {ben}, {state}, {app_proc}, {website}, NOW(), NOW());\n"""
            f.write(sql)
            
    print(f"Generated SQL file with {len(df)} inserts. Executing via mysql.exe...")
    cmd = [
        "mysql",
        "-u", "root",
        "-pTanisha@22",
        "-P", "3307",
        "-h", "127.0.0.1",
        "--default-character-set=utf8mb4",
        "schemesaathi_db"
    ]
    
    with open(sql_path, "r", encoding="utf-8") as f_in:
        res = subprocess.run(cmd, stdin=f_in, capture_output=True, text=True)
        if res.returncode != 0:
            print("Error executing MySQL import:", res.stderr)
        else:
            print("MySQL import executed successfully!")
            
    # Verify count
    verify_cmd = [
        "mysql",
        "-u", "root",
        "-pTanisha@22",
        "-P", "3307",
        "-h", "127.0.0.1",
        "-e", "USE schemesaathi_db; SELECT COUNT(*) as total_schemes FROM schemes;"
    ]
    res_count = subprocess.run(verify_cmd, capture_output=True, text=True)
    print("Database Verification:")
    print(res_count.stdout)

if __name__ == "__main__":
    df = update_csv()
    update_mysql(df)
