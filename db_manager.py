import mysql.connector
from mysql.connector import Error

class DBManager:
    def __init__(self, host, database, user, password):
        self.host = host
        self.database = database
        self.user = user
        self.password = password
        self.connection = None

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password,
            )
            if self.connection.is_connected():
                print('Connected to MySQL server!')
            return self.connection
        except Error as e:
            print(f'Error connecting to MySQL server: {e}')
            return None
    def close(self):
            if self.connection and self.connection.is_connected():
               self.connection.close()
               print('MySQL connection is closed')

    def execute_query(self, query, params = None):
            cursor = None
            try:
                if not self.connection or not self.connection.is_connected():
                    self.connect()
                cursor = self.connection.cursor()
                if params:
                    cursor.execute(query, params)
                else:
                    cursor.execute(query)
                    self.connection.commit()
                    return cursor.lastrowid

            except Error as e:
                print(f"Error querying execution:{query}'")
                print(f'Error details:{e}')
                self.connection.rollback()

            finally:
                if cursor:
                    cursor.close()

    def select_query(self, query, params = None):
            cursor = None
            result = None
            try:
                if not self.connection or not self.connection.is_connected():
                    self.connect()
                cursor = self.connection.cursor(dictionary = True)
                if params:
                    cursor.execute(query, params)
                else:
                    cursor.execute(query)
                result = cursor.fetchall()

            except Error as e:
                print(f"Error execution SELECT:'{query}'")
                print(f'Error details:{e}')

            finally:
                if cursor:
                    cursor.close()
                return result


if __name__ == '__main__':
    db = DBManager(
    host = 'localhost',
    database = 'personal_finance',
    user = 'root',
    password = ''
    )
    db.connect()
    print('\n ---TEST INSERT---')
    insert_query = 'INSERT INTO expenses (amount, date, description, category_id) VALUES (%s, %s, %s, %s)'
    params = (50000.00, '2025-10-29', 'Cơm trưa văn phòng', 1)
    last_id = db.execute_query(insert_query, params)
    if last_id:
        print(f'Add spending success. ID: {last_id}')

    print('\n ---TEST SELECT---')
    select_all_query = 'SELECT * FROM expenses'
    expenses = db.select_query(select_all_query)
    if expenses:
        print('Expense list:')
        for exp in expenses:
            print(exp)
    else:
        print('No spending in db.')
    db.close()

