"""
SQL-Connector and Database information
"""
import mysql.connector
from Config import USER, PASSWORD, HOST, DATABASE


# Custom error for database connection problems
class DbConnectionError(Exception):
    pass


# Connect to the MySQL database
def _connect_to_db():
    cnx = mysql.connector.connect(
        host=HOST,
        user=USER,
        password=PASSWORD,
        auth_plugin='mysql_native_password',
        database=DATABASE
    )
    return cnx


# Get all pet details from the database
def get_all_pet_details_db():
    db_connection = None
    try:
        db_connection = _connect_to_db()
        cur = db_connection.cursor()
        print(f"Connected to DB: {DATABASE}")

        query = """SELECT * FROM pets"""
        cur.execute(query)
        result = cur.fetchall()

        cur.close()
        return result

    except Exception:
        raise DbConnectionError("Failed to interpret data from database.")

    finally:
        if db_connection:
            db_connection.close()
            print("DB connection is closed")


# Get only AVAILABLE pets
def get_all_available_pets():
    db_connection = None
    try:
        db_connection = _connect_to_db()
        cur = db_connection.cursor()
        print(f"Connected to DB: {DATABASE}")

        query = """SELECT * FROM pets WHERE adoption_status = 'available'"""
        cur.execute(query)
        result = cur.fetchall()

        cur.close()
        return result

    except Exception:
        raise DbConnectionError("Failed to interpret data from database.")

    finally:
        if db_connection:
            db_connection.close()
            print("DB connection is closed")


# Get only ADOPTED pets
def get_all_adopted_pets():
    db_connection = None
    try:
        db_connection = _connect_to_db()
        cur = db_connection.cursor()
        print(f"Connected to DB: {DATABASE}")

        query = """SELECT * FROM pets WHERE adoption_status = 'adopted'"""
        cur.execute(query)
        result = cur.fetchall()

        cur.close()
        return result

    except Exception:
        raise DbConnectionError("Failed to interpret data from database.")

    finally:
        if db_connection:
            db_connection.close()
            print("DB connection is closed")


# Add a new pet to the database
def add_new_pet_db(new_pet_dict):
    db_connection = None
    try:
        db_connection = _connect_to_db()
        cur = db_connection.cursor()
        print(f"Connected to DB: {DATABASE}")

        print("ADD THIS PET TO DB:", new_pet_dict)

        # SQL command to insert new data
        query = """
        INSERT INTO pets (pet_name, pet_species, pet_gender, pet_age, pet_description, adoption_status, location, date_added)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        values = (
            new_pet_dict['pet_name'],
            new_pet_dict['pet_species'],
            new_pet_dict['pet_gender'],
            new_pet_dict['pet_age'],
            new_pet_dict['pet_description'],
            new_pet_dict['adoption_status'],
            new_pet_dict['location'],
            new_pet_dict['date_added']
        )

        cur.execute(query, values)
        db_connection.commit()
        print(" Pet added to database.")

        query = """SELECT * FROM pets"""
        cur.execute(query)
        result = cur.fetchall()

        cur.close()
        return result

    except Exception:
        raise DbConnectionError("Failed to interpret data from database.")

    finally:
        if db_connection:
            db_connection.close()
            print("DB connection is closed")


# Delete an item by ID
def delete_pet_by_id(id):
    try:
        db_connection = _connect_to_db()
        cur = db_connection.cursor()
        print("Connected to DB: %s" % DATABASE)

        # Delete query
        del_query = """DELETE FROM pets WHERE id = %s"""
        cur.execute(del_query, (id,))
        db_connection.commit()

        print(f"Pet with id {id} deleted successfully.")

        # Get remaining items to show updated list
        select_query = "SELECT * FROM pets"
        cur.execute(select_query)
        remaining_records = cur.fetchall()

        cur.close()
        return remaining_records

    except Exception:
        raise DbConnectionError("Failed to interpret data from database.")

    finally:
        if db_connection:
            db_connection.close()
            print("DB connection is closed")



if __name__ == "__main__":
    print("TESTING DB CONNECTION")
    print(get_all_pet_details_db())