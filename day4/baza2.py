# baza danych - systemy przetwarzania, przechowywania danych, silnik
# bazy relacyjne, nierelacyjne
# sql, nosql
# MySql, Oracle, MsSql, postgess, db2
# terradata
# sqlite

import sqlite3

try:
    conn = sqlite3.connect("baza_danych.db")
    c = conn.cursor()
    print("Baza danych została podłaczona")

    query = """
    CREATE TABLE IF NOT EXISTS developers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    salary REAL NOT NULL);
            """

    c.execute(query)
    conn.commit()

    insert = "INSERT INTO developers (id,name,salary) VALUES (1,'Radek',13000);"
    # c.execute(insert)
    # conn.commit()

    select = "SELECT * FROM developers;"
    for row in c.execute(select):
        print(row)  # (1, 'Radek', 13000.0)

except sqlite3.Error as e:
    print("Bład:", e)
finally:
    if conn:
        conn.close()
        print("Połaczenie zostało zamknięte")

# sqldeveloper, phpMyAdmin, pgAdmin, DBeaver, DbBrowser
