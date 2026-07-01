import sqlite3

def dml_ddl(query): # CREATE/ALTER/DROP TABLE | UPDATE/INSERT/DELETE
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query)
    conn.commit()
    conn.close()

def dql(query): # SELECT
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query)
    result = cursor.fetchall()
    print(result)
    conn.close()

if __name__ == "__main__":
    query = """
        CREATE TABLE IF NOT EXISTS livros (
        isbn TEXT PRIMARY KEY,
        titulo TEXT,
        autor TEXT
        );
        """
    query_insert = "INSERT INTO livros VALUES('2', 'qualquer titulo', 'qualquer autor');"
    query_update = "UPDATE livros SET autor = 'Rubens Lemos' WHERE isbn = '1';"
    #dml_ddl(query_update)
    query_query = "SELECT * FROM livros;"
    dql(query_query)