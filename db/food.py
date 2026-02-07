import sqlite3 

conn_f=sqlite3.connect("food.db")
cursor_f=conn_f.cursor()

cursor_f.executescript("""
    CREATE TABLE IF NOT EXISTS food(
        name TEXT,
        price INT
    );

    INSERT INTO food(name, price) VALUES("пицца маргарита",10);
    INSERT INTO food(name, price) VALUES("пицца сырная",15);
    INSERT INTO food(name, price) VALUES("пицца с мясом ",20);
    
""")

conn_f.commit()
conn_f.close()

