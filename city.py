import sqlite3
import pandas as pd

conn = sqlite3.connect('cities.db')
conn.execute("DROP TABLE IF EXISTS City;")
conn.execute("""
CREATE TABLE City(
City_id  INTEGER  PRIMARY KEY,
City_name  TEXT  NOT NULL UNIQUE,
Country  TEXT  NOT NULL,
population INTEGER,
Is_Capital TEXT  DEFAULT 'No'
);
""")
conn.commit()
print("Table created succesfuly")

conn.execute("INSERT INTO City VALUES (1,'tokyo','japan',13960000,'Yes');")
conn.execute("INSERT INTO City VALUES (2,'nairobi','kenya',738600,'Yes');")
conn.execute("INSERT INTO City VALUES (3,'india','delhi',67360,'No');")
conn.execute("INSERT INTO City VALUES (4,'USA','los angeles',98765,'NO');")
conn.execute("INSERT INTO City VALUES (1,'london','UK',98653420,'Yes');")
conn.execute("INSERT INTO City (City_id,City_name,country)VALUES(6,'sydney','australia');")

conn.commit()
print("Rows inserted succesfuly")
cities=pd.read_sql("SELECT*FROM City;",conn)
print(cities)

print("\n----Testing PRIMARY KEY----")
try:
    conn.execute("INSERT INTO City VALUES(1,'cairo','egypt',7766554,'Yes');")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("rejected:",e)
    print("City_id 1 aldready belongs to tokyo-PRIMARY KEY must be unique")

print("\n----Testing NOT NULL----")
try:
    conn.execute("INSERT INTO City VALUES(1,'cairo','egypt',7766554,'Yes');")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("rejected:",e)
    print("City_id 1 aldready belongs to tokyo-PRIMARY KEY must be unique")
