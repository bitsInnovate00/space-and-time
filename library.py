import sqlite3
import pandas as pd
conn=sqlite3.connect(':memory:')

conn.execute("""CREATE TABLE author(
    author_id INTEGER PRIMATY KEY,
    author_name TEXT NOT NULL UNIQUE
)""")

conn.execute("""CREATE TABLE book(
    book_id INTEGER PRIMATY KEY,
    book_title TEXT NOT NULL,
    author_id INTEGER
)""")

conn.executemany("INSERT INTO author VALUES(?,?)",[
    (1,'Roald Dahl'),
    (2,'J.K Rowling'),
    (3,'Rick Riordan'),
    (4,'Jeff Kiney'),
    (5,'Dav Pilkey'),
    (6,'Lemony Sniket'),
])

conn.executemany("INSERT INTO book VALUES(?,?,?)",[
    (1,'charlie and the chovcolate factory',1),
    (2,'james and the giant peach',1),
    (3,'harry potter and the philosophers stone',2),
    (4,'harry potter and the chamber of secrets',2),
    (5,'the lightning thief',3),
    (3,'the sea of monsters',3),
    (3,'diary of a wimpy kid',4),
])
conn.commit
authors=pd.read_sql("SELECT*FROM author",conn)
books=pd.read_sql("SELECT*FROM book",conn)
print("author table:")
print(books)
print()

inner=pd.read_sql(
    "SELECT author.author_name,book.book_title"
    "FROM author LEFT JOIN book ON author.author_id=book.author_id",conn
)
print("LEFT JOIN all authors,NULL where no book found:")
print(left)
print

cross=pd.read_sql(
    "SELECT author.author_name,book.book_title"
    "FROM author CROSS JOIN book WHERE author.athor_id<=2",conn
)
print("CROSS JOIN-first 2 authors paired with every book:")
print(cross)
print
union=pd.read_sql(
    "SELECT author_name AS name,'author' AS type FROM author"
    "UNION"
    "SELECT bookk_title AS name,'book' AS type FROM book",conn
)
print("UNION-all author names and book titles combined:")
print(union)

conn.close