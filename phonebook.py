import csv
from connect import get_connection


# =========================
# CREATE TABLE
# =========================
def create_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS contacts (
        id SERIAL PRIMARY KEY,
        name VARCHAR(100),
        phone VARCHAR(20)
    )
    """)

    conn.commit()
    cur.close()
    conn.close()
    print("Table ready")


# =========================
# INSERT FROM CSV
# =========================
def insert_from_csv():
    conn = get_connection()
    cur = conn.cursor()

    try:
        with open("contacts.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                cur.execute(
                    "INSERT INTO contacts (name, phone) VALUES (%s, %s)",
                    (row["name"], row["phone"])
                )

        conn.commit()
        print("CSV data inserted")

    except FileNotFoundError:
        print("contacts.csv not found!")

    cur.close()
    conn.close()


# =========================
# INSERT FROM CONSOLE
# =========================
def insert_from_console():
    name = input("Enter name: ")
    phone = input("Enter phone: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO contacts (name, phone) VALUES (%s, %s)",
        (name, phone)
    )

    conn.commit()
    cur.close()
    conn.close()
    print("Contact added")


# =========================
# UPDATE PHONE
# =========================
def update_phone():
    name = input("Enter name: ")
    new_phone = input("Enter new phone: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "UPDATE contacts SET phone=%s WHERE name=%s",
        (new_phone, name)
    )

    conn.commit()
    cur.close()
    conn.close()
    print("Phone updated")


# =========================
# UPDATE NAME
# =========================
def update_name():
    phone = input("Enter phone: ")
    new_name = input("Enter new name: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "UPDATE contacts SET name=%s WHERE phone=%s",
        (new_name, phone)
    )

    conn.commit()
    cur.close()
    conn.close()
    print("Name updated")


# =========================
# SEARCH BY NAME
# =========================
def search_by_name():
    keyword = input("Enter name: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM contacts WHERE name ILIKE %s",
        ('%' + keyword + '%',)
    )

    rows = cur.fetchall()

    if not rows:
        print("No results")

    for row in rows:
        print(row)

    cur.close()
    conn.close()


# =========================
# SEARCH BY PHONE PREFIX
# =========================
def search_by_phone():
    prefix = input("Enter phone prefix: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM contacts WHERE phone LIKE %s",
        (prefix + '%',)
    )

    rows = cur.fetchall()

    if not rows:
        print("No results")

    for row in rows:
        print(row)

    cur.close()
    conn.close()


# =========================
# DELETE BY NAME
# =========================
def delete_by_name():
    name = input("Enter name: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM contacts WHERE name=%s",
        (name,)
    )

    conn.commit()
    cur.close()
    conn.close()
    print("Deleted")


# =========================
# DELETE BY PHONE
# =========================
def delete_by_phone():
    phone = input("Enter phone: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM contacts WHERE phone=%s",
        (phone,)
    )

    conn.commit()
    cur.close()
    conn.close()
    print("Deleted")


# =========================
# MENU
# =========================
def main():
    create_table()

    while True:
        print("\n===== PHONEBOOK MENU =====")
        print("1. Import from CSV")
        print("2. Add contact")
        print("3. Update phone")
        print("4. Update name")
        print("5. Search by name")
        print("6. Search by phone")
        print("7. Delete by name")
        print("8. Delete by phone")
        print("9. Exit")

        choice = input("Choose: ")

        if choice == "1":
            insert_from_csv()
        elif choice == "2":
            insert_from_console()
        elif choice == "3":
            update_phone()
        elif choice == "4":
            update_name()
        elif choice == "5":
            search_by_name()
        elif choice == "6":
            search_by_phone()
        elif choice == "7":
            delete_by_name()
        elif choice == "8":
            delete_by_phone()
        elif choice == "9":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()