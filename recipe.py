import sqlite3
import pandas as pd

conn=sqlite3.connect(':memory:')
conn.execute("CREATE TABLE recipe(recipe_id INTEGER PRIMARY KEY,recipe_name TEXT NOT NULL,cusine TEXT NOT NULL,prep_mins INTEGER NOT NULL)")
conn.execute("CREATE TABLE ingredient(ingredient_id INTEGER PRIMARY KEY,recipe_id INTEGER NOT NULL,item TEXT NOT NULL,quantity_g INTEGER NOT NULL)")

conn.executemany("INSERT INTO recipe VALUES(?,?,?,?)",[
    (1,'pasta','italian',20),      
    (2,'tacos','mexican',15), 
    (3,'sushi','japaneese',45), 
    (4,'pizza','italian',30), 
    (5,'salad','greek',10), 
])

conn.executemany("INSERT INTO ingredient VALUES(?,?,?,?)",[
    (1,1,'pasta',200),
    (2,1,'sauce',150),
    (3,2,'tortilla',80),
    (4,2,'beef',120),
    (5,3,'salmon',180),
    (6,4,'dough',250),
    (7,5,'lettuce',50),
    (8,5,'feta',40),
])
conn.commit()

print("recipe table:")
print(pd.read_sql("SELECT*FROM recipe",conn))
print()
print("ingredient table:")
print(pd.read_sql("SELECT*FROM ingredient",conn))
print()

col_alias=pd.read_sql(
    "SELECT recipe_name AS dish,cuisine AS style,prep_mins AS time" 
    "FROM recipe",
    conn
)
print("column aliases--dish,style,time")
print(col_alias)
print()

tbl_alias=pd.read_sql(
    "SELECT r.recipe_name,ing.item,ing.quantity_g AS grams"
    "FROM recipe AS r"
    "INNER JOIN ingredient AS ing"
    "ON r.recipe_id=ing.recipe_id",
    conn
)
print("table aliases--r for recipe,ing for ingredient:")
print(tbl_alias)
print()

large_ingr=pd.read_sql(
    "SELECT recipe_name AS dish,cuisine AS style"
    "FROM recipe"
    "WHERE recipe_id IN("
    "SELECT recipe_id FROM ingredient WHERE quantity_g>100"
    ")",
    conn
)
print("subquery with IN--recipes with an ingredient over 100g:")
print(large_ingr)
print()
quickest=pd.read_sql(
    "SELECT recipe_name AS dish,prep_mins AS time"
    "FROM recipe"
    "WHERE prep_mins=(SELECT MIN(prep_mins)FROM recipe)",
    conn
)
print("subquery with =--the quickest recipe to prepare:")
print(quickest)

conn.close()