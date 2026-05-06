import mysql.connector

class Database:
    def __init__(self):
        self.con = mysql.connector.connect(
            host="localhost",
            port=3307,
            user="root",
            password="Mysql@123",
            database="indigo_airlines"
        )
        self.cur = self.con.cursor()

        self.cur.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            flight VARCHAR(100),
            source VARCHAR(100),
            destination VARCHAR(100),
            date VARCHAR(50),
            price VARCHAR(20)
        )
        """)
        self.con.commit()

    def insert_booking(self, name, flight, source, destination, date, price):
        self.cur.execute("""
        INSERT INTO bookings (name, flight, source, destination, date, price)
        VALUES (%s,%s,%s,%s,%s,%s)
        """, (name, flight, source, destination, date, price))
        self.con.commit()

    def fetch_all(self):
        self.cur.execute("SELECT * FROM bookings")
        return self.cur.fetchall()

    def delete(self, id):
        self.cur.execute("DELETE FROM bookings WHERE id=%s", (id,))
        self.con.commit()