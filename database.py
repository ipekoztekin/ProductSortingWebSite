import pyodbc

def get_db_connection():
    conn = pyodbc.connect(
        'DRIVER={ODBC Driver 17 for SQL Server};'
        'SERVER=IPEK\\SQLEXPRESS;'
        'DATABASE=guldb_;'
        'Trusted_Connection=yes;'
    )
    return conn
