import mysql.connector
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Harini@717",
        database="expense_db"
    )
def init_db():
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS expenses(
                   id INT AUTO_INCREMENT PRIMARY KEY,
                   date DATE,
                   category VARCHAR(100),
                   amount DECIMAL(10,2),
                   description TEXT)''')
    conn.commit()
    conn.close()

def add_expense(date,category,amount,description):
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute("INSERT INTO expenses(date,category,amount,description)VALUES(%s, %s, %s,%s)",
                   (date,category,amount,description))
    conn.commit()
    conn.close()

def get_expenses():
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM expenses")
    data=cursor.fetchall()
    conn.close()
    return data
def delete_expense(expense_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id = %s", (expense_id,))
    conn.commit()
    cursor.close()
    conn.close()
