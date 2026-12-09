import os
import mysql.connector

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


def connect():
    con = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "hill_station_tourism")
    )
    return con


def pause():
    input("\nPress Enter to continue...")


def customer_management(con):
    while True:
        print("\n===== CUSTOMER MANAGEMENT =====")
        print("1. Register Customer")
        print("2. Display Customers")
        print("3. Update Customer")
        print("4. Delete Customer")
        print("5. Back")
        ch = int(input("Enter your choice: "))
        cur = con.cursor()

        if ch == 1:
            cid = int(input("Enter Customer ID: "))
            name = input("Enter Customer Name: ")
            phone = input("Enter Phone: ")
            email = input("Enter Email: ")
            city = input("Enter City: ")
            cur.execute(
                "INSERT INTO customer VALUES (%s,%s,%s,%s,%s)",
                (cid, name, phone, email, city)
            )
            con.commit()
            print("Customer registered successfully.")

        elif ch == 2:
            cur.execute("SELECT * FROM customer")
            for row in cur.fetchall():
                print(row)

        elif ch == 3:
            cid = int(input("Enter Customer ID to update: "))
            phone = input("Enter new phone number: ")
            email = input("Enter new email: ")
            cur.execute(
                "UPDATE customer SET phone=%s, email=%s WHERE customer_id=%s",
                (phone, email, cid)
            )
            con.commit()
            print("Customer details updated.")

        elif ch == 4:
            cid = int(input("Enter Customer ID to delete: "))
            cur.execute("DELETE FROM customer WHERE customer_id=%s", (cid,))
            con.commit()
            print("Customer deleted.")

        elif ch == 5:
            cur.close()
            break

        else:
            print("Invalid choice.")

        cur.close()
        if ch != 5:
            pause()


def hill_station_management(con):
    while True:
        print("\n===== HILL STATION MANAGEMENT =====")
        print("1. Display All Hill Stations")
        print("2. Search by State")
        print("3. Back")
        ch = int(input("Enter your choice: "))
        cur = con.cursor()

        if ch == 1:
            cur.execute(
                "SELECT hill_id,state,hill_name,major_destination "
                "FROM hill_station ORDER BY state"
            )
            for row in cur.fetchall():
                print(row)

        elif ch == 2:
            state = input("Enter state name: ")
            cur.execute("SELECT * FROM hill_station WHERE state=%s", (state,))
            for row in cur.fetchall():
                print(row)

        elif ch == 3:
            cur.close()
            break

        else:
            print("Invalid choice.")

        cur.close()
        if ch != 3:
            pause()


def package_management(con):
    while True:
        print("\n===== PACKAGE MANAGEMENT =====")
        print("1. Display All Packages")
        print("2. Search Package")
        print("3. Back")
        ch = int(input("Enter your choice: "))
        cur = con.cursor()

        if ch == 1:
            sql = """SELECT p.package_id,h.hill_name,p.package_name,
                     p.days,p.package_price
                     FROM `package` p JOIN hill_station h
                     ON p.hill_id=h.hill_id ORDER BY p.package_price"""
            cur.execute(sql)
            for row in cur.fetchall():
                print(row)

        elif ch == 2:
            pid = int(input("Enter Package ID: "))
            sql = """SELECT p.package_id,p.package_name,h.hill_name,
                     p.days,p.travel_expense,p.package_price
                     FROM `package` p JOIN hill_station h
                     ON p.hill_id=h.hill_id WHERE p.package_id=%s"""
            cur.execute(sql, (pid,))
            row = cur.fetchone()
            if row:
                print(row)
            else:
                print("Package not found.")

        elif ch == 3:
            cur.close()
            break

        else:
            print("Invalid choice.")

        cur.close()
        if ch != 3:
            pause()


def hotel_management(con):
    cur = con.cursor()
    sql = """SELECT hotel.hotel_id,hotel.hotel_name,
             hill_station.hill_name,hotel.hotel_type,
             hotel.room_charge
             FROM hotel
             JOIN hill_station
             ON hotel.hill_id=hill_station.hill_id
             ORDER BY hotel.room_charge"""
    cur.execute(sql)
    print("\n===== HOTELS / RESORTS =====")
    for row in cur.fetchall():
        print(row)
    cur.close()


def vehicle_management(con):
    cur = con.cursor()
    cur.execute("SELECT * FROM vehicle ORDER BY travel_charge")
    print("\n===== VEHICLES =====")
    for row in cur.fetchall():
        print(row)
    cur.close()


def select_trip(con):
    cur = con.cursor()

    print("\n===== SELECT YOUR TRIP =====")
    print("\nAVAILABLE STATES AND HILL STATIONS")
    cur.execute("SELECT hill_id,state,hill_name FROM hill_station ORDER BY state")
    for row in cur.fetchall():
        print(row)

    state = input("\nEnter the state you want to visit: ")
    cur.execute("SELECT hill_id,hill_name FROM hill_station WHERE state=%s", (state,))
    places = cur.fetchall()

    print("\nHill stations in", state)
    for row in places:
        print(row)

    hill_id = int(input("Enter Hill Station ID: "))

    print("\nAVAILABLE PACKAGES")
    cur.execute(
        "SELECT package_id,package_name,days,package_price "
        "FROM `package` WHERE hill_id=%s",
        (hill_id,)
    )
    for row in cur.fetchall():
        print(row)

    package_id = int(input("Enter Package ID: "))

    print("\nAVAILABLE VEHICLES")
    cur.execute("SELECT vehicle_id,vehicle_name,vehicle_type,travel_charge FROM vehicle")
    for row in cur.fetchall():
        print(row)

    vehicle_id = int(input("Enter Vehicle ID: "))

    cid = int(input("\nEnter Customer ID: "))
    bid = int(input("Enter Booking ID: "))
    booking_date = input("Enter Booking Date (YYYY-MM-DD): ")
    travel_date = input("Enter Travel Date (YYYY-MM-DD): ")
    people = int(input("Enter Number of People: "))

    cur.execute("SELECT package_price FROM `package` WHERE package_id=%s", (package_id,))
    package = cur.fetchone()

    cur.execute("SELECT travel_charge FROM vehicle WHERE vehicle_id=%s", (vehicle_id,))
    vehicle = cur.fetchone()

    if package and vehicle:
        total = (float(package[0]) + float(vehicle[0])) * people

        data = (
            bid, cid, hill_id, package_id, vehicle_id,
            booking_date, travel_date, people, total, "Confirmed"
        )

        cur.execute("INSERT INTO booking VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)", data)
        con.commit()

        print("\nTrip registered successfully.")
        print("State:", state)
        print("Hill Station ID:", hill_id)
        print("Package ID:", package_id)
        print("Vehicle ID:", vehicle_id)
        print("Total Amount =", total)
    else:
        print("Invalid package or vehicle.")

    cur.close()


def booking_management(con):
    while True:
        print("\n===== BOOKING MANAGEMENT =====")
        print("1. Select Trip and Create Booking")
        print("2. Display Bookings")
        print("3. Update Booking")
        print("4. Delete Booking")
        print("5. Back")
        ch = int(input("Enter your choice: "))
        cur = con.cursor()

        if ch == 1:
            cur.close()
            select_trip(con)
            pause()
            continue

        elif ch == 2:
            sql = """SELECT b.booking_id,c.customer_name,
                     h.state,h.hill_name,p.package_name,
                     v.vehicle_name,b.travel_date,
                     b.number_of_people,b.total_amount,
                     b.booking_status
                     FROM booking b
                     JOIN customer c ON b.customer_id=c.customer_id
                     JOIN hill_station h ON b.hill_id=h.hill_id
                     JOIN `package` p ON b.package_id=p.package_id
                     JOIN vehicle v ON b.vehicle_id=v.vehicle_id
                     ORDER BY b.booking_date"""
            cur.execute(sql)
            print("\n===== BOOKING DETAILS =====")
            for row in cur.fetchall():
                print(row)

        elif ch == 3:
            bid = int(input("Enter Booking ID: "))
            status = input("Enter new booking status: ")
            cur.execute("UPDATE booking SET booking_status=%s WHERE booking_id=%s", (status, bid))
            con.commit()
            print("Booking status updated.")

        elif ch == 4:
            bid = int(input("Enter Booking ID to delete: "))
            cur.execute("DELETE FROM booking WHERE booking_id=%s", (bid,))
            con.commit()
            print("Booking deleted.")

        elif ch == 5:
            cur.close()
            break

        else:
            print("Invalid choice.")

        cur.close()
        if ch != 5:
            pause()


def tourism_reports(con):
    cur = con.cursor()

    print("\n===== TOURISM REPORTS =====")

    print("\n1. Number of Hill Stations in Each State")
    cur.execute("SELECT state,COUNT(*) FROM hill_station GROUP BY state")
    for row in cur.fetchall():
        print(row)

    print("\n2. Average Package Price")
    cur.execute("SELECT AVG(package_price) FROM `package`")
    print(cur.fetchone()[0])

    print("\n3. Maximum Package Price")
    cur.execute("SELECT MAX(package_price) FROM `package`")
    print(cur.fetchone()[0])

    print("\n4. Minimum Package Price")
    cur.execute("SELECT MIN(package_price) FROM `package`")
    print(cur.fetchone()[0])

    print("\n5. Total Booking Amount")
    cur.execute("SELECT SUM(total_amount) FROM booking")
    total = cur.fetchone()[0]
    print(total if total else "No bookings available.")

    print("\n6. Total Number of Bookings")
    cur.execute("SELECT COUNT(*) FROM booking")
    print(cur.fetchone()[0])

    cur.close()


def main():
    con = connect()

    while True:
        print("\n==============================================")
        print("   INDIAN HILL STATION TOURISM MANAGEMENT")
        print("==============================================")
        print("1. Hill Station Management")
        print("2. Package Management")
        print("3. Hotel / Resort Management")
        print("4. Vehicle Management")
        print("5. Customer Management")
        print("6. Booking Management")
        print("7. Tourism Reports")
        print("8. Exit")

        ch = int(input("Enter your choice: "))

        if ch == 1:
            hill_station_management(con)
        elif ch == 2:
            package_management(con)
        elif ch == 3:
            hotel_management(con)
            pause()
        elif ch == 4:
            vehicle_management(con)
            pause()
        elif ch == 5:
            customer_management(con)
        elif ch == 6:
            booking_management(con)
        elif ch == 7:
            tourism_reports(con)
            pause()
        elif ch == 8:
            print("Thank you for using the system.")
            con.close()
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
