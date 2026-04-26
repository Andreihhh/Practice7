from connect import conn, cur
import csv

# создаем таблицу
cur.execute("""
CREATE TABLE IF NOT EXISTS contacts (
    id SERIAL PRIMARY KEY,
    name TEXT,
    phone TEXT
)
""")
conn.commit()


while True:
    print("\n1 - Add")
    print("2 - Show")
    print("3 - Search")
    print("4 - Update")
    print("5 - Delete")
    print("6 - Import CSV")
    print("0 - Exit")

    choice = input("Choose: ")

    # ADD
    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")

        cur.execute(
            "INSERT INTO contacts (name, phone) VALUES (%s, %s)",
            (name, phone)
        )
        conn.commit()

    # SHOW 
    elif choice == "2":
        cur.execute("SELECT * FROM contacts")
        for row in cur.fetchall():
            print(row)

    # SEARCH 
    elif choice == "3":
        name = input("Search name: ")

        cur.execute(
            "SELECT * FROM contacts WHERE name ILIKE %s",
            ('%' + name + '%',)
        )
        print(cur.fetchall())

    # UPDATE
    elif choice == "4":
        name = input("Who to update: ")
        new_phone = input("New phone: ")

        cur.execute(
            "UPDATE contacts SET phone=%s WHERE name=%s",
            (new_phone, name)
        )
        conn.commit()

    # DELETE
    elif choice == "5":
        name = input("Who to delete: ")

        cur.execute(
            "DELETE FROM contacts WHERE name=%s",
            (name,)
        )
        conn.commit()

    # CSV
    elif choice == "6":
        with open("contacts.csv", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                cur.execute(
                    "INSERT INTO contacts (name, phone) VALUES (%s, %s)",
                    (row[0], row[1])
                )
        conn.commit()

    # EXIT 
    elif choice == "0":
        break

# закрытие
cur.close()
conn.close()