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
except sqlite3.Error as e:
    print("Bład:", e)
finally:
    if conn:
        conn.close()
        print("Połaczenie zostało zamknięte")

# sqldeveloper, phpMyAdmin, pgAdmin, DBeaver, DbBrowser
