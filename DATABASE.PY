import sqlite3
import datetime

hotelData = {
    "reservations": [
        {
            "otaId": 2,
            "accountPropertyId": 1,
            "reservationId": "reser111",
            "status": "confirmed",
            "checkIn": "2026-04-01",
            "checkOut": "2026-04-05",
            "nights": 4,
            "currency": "USD",
            "language": "ENG",
            "totalAmount": 1500.00,
            "specialRequests": "Early check-in",
            "guestComments": "VIP Guest",
            "createdAt": "2026-02-12 13:21:34",
            "updatedAt": "2026-02-12 13:21:34"
        }
    ],
    "reservationRooms": [
        {
            "reservationId": 1,
            "roomType": "Executive Suite",
            "adults": 2,
            "children": 0,
            "roomTotal": 1200.00
        }
    ],
    "reservationDailyPrices": [
        {"reservationRoomId": 1, "stayDate": "2026-04-01", "finalPrice": 300.00},
        {"reservationRoomId": 1, "stayDate": "2026-04-02", "finalPrice": 300.00},
        {"reservationRoomId": 1, "stayDate": "2026-04-03", "finalPrice": 300.00},
        {"reservationRoomId": 1, "stayDate": "2026-04-04", "finalPrice": 300.00}
    ],
    "reservationPayments": [
        {"reservationId": 1, "paymentSource": "OTA", "amount": 1500.00, "status": "paid"}
    ]
}

def setupSqliteDatabase():
    try:
        print("Database file is being created..")
        conn = sqlite3.connect('hotelData.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS reservations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                otaId INTEGER, accountPropertyId INTEGER, reservationId TEXT,
                status TEXT, checkIn TEXT, checkOut TEXT, nights INTEGER,
                currency TEXT, language TEXT, totalAmount REAL,
                specialRequests TEXT, guestComments TEXT,
                createdAt TEXT, updatedAt TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS reservationRooms (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                reservationId INTEGER, roomType TEXT, adults INTEGER,
                children INTEGER, roomTotal REAL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS reservationDailyPrices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                reservationRoomId INTEGER, stayDate TEXT, finalPrice REAL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS reservationPayments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                reservationId INTEGER, paymentSource TEXT, amount REAL, status TEXT
            )
        ''')
        
        print("Data is inserting...")        
        
        for r in hotelData["reservations"]:
            cursor.execute('''
                INSERT INTO reservations (otaId, accountPropertyId, reservationId, status, checkIn, checkOut, nights, currency, language, totalAmount, specialRequests, guestComments, createdAt, updatedAt)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (r['otaId'], r['accountPropertyId'], r['reservationId'], r['status'], r['checkIn'], r['checkOut'], r['nights'], r['currency'], r['language'], r['totalAmount'], r['specialRequests'], r['guestComments'], r['createdAt'], r['updatedAt']))
            
        for rr in hotelData["reservationRooms"]:
            cursor.execute('INSERT INTO reservationRooms (reservationId, roomType, adults, children, roomTotal) VALUES (?, ?, ?, ?, ?)', 
                           (rr['reservationId'], rr['roomType'], rr['adults'], rr['children'], rr['roomTotal']))
                           
        for dp in hotelData["reservationDailyPrices"]:
            cursor.execute('INSERT INTO reservationDailyPrices (reservationRoomId, stayDate, finalPrice) VALUES (?, ?, ?)', 
                           (dp['reservationRoomId'], dp['stayDate'], dp['finalPrice']))
                           
        for pay in hotelData["reservationPayments"]:
            cursor.execute('INSERT INTO reservationPayments (reservationId, paymentSource, amount, status) VALUES (?, ?, ?, ?)', 
                           (pay['reservationId'], pay['paymentSource'], pay['amount'], pay['status']))
                           
        conn.commit()
        print("congratulation your data is inserted successfully in SQLite database!")
        
    except sqlite3.Error as e:
        print(f"Error aayi: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    setupSqliteDatabase()