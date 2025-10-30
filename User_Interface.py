
"""Client side / Command Line Interface
For the Pet Adoption Portal
"""

import requests
import json
from tabulate import tabulate
import datetime

# Table headers for tabulate
headers = ["Pet ID", "Pet Name", "Species", "Gender", "Age", "Description", "Status", "Location", "Date Added"]

# API ENDPOINTS
BASE_URL = "http://127.0.0.1:5000/pet-adoption"


# View all pets
def show_all_pets():
    """Send GET request to show all pets."""
    endpoint = f"{BASE_URL}"
    return requests.get(endpoint).json()


# View available pets
def get_available_pets():
    """Send GET request to show available pets."""
    endpoint = f"{BASE_URL}/available"
    return requests.get(endpoint).json()


# View adopted pets
def get_adopted_pets():
    """Send GET request to show adopted pets."""
    endpoint = f"{BASE_URL}/adopted"
    return requests.get(endpoint).json()


# Add a new pet
def add_new_pet_db(new_pet_dict):
    """Send POST request to add new pet."""
    endpoint = f"{BASE_URL}/add-new"
    result = requests.post(
        endpoint,
        headers={'content-type': 'application/json'},
        data=json.dumps(new_pet_dict)
    )
    return result.json()


# Delete a pet by ID
def delete_pet_by_id(pet_id):
    """Send DELETE request to remove pet by ID."""
    endpoint = f"{BASE_URL}/delete-pet/{pet_id}"
    result = requests.delete(endpoint).json()
    return result


# Interactive main menu
def access_pet_adoption_system():
    """The main interactive CLI menu for Pet Adoption Portal."""
    while True:
        print("\n🐾 Welcome to the Pet Adoption Portal 🐾")
        print("1) See all pets in the system")
        print("2) See available pets for adoption")
        print("3) See adopted pets")
        print("4) Add a new pet to the system")
        print("5) Delete a pet record")
        print("6) Exit")

        choice = input("\nEnter your choice: ").strip()

        # Option 1 - Show all pets
        if choice == "1":
            table = tabulate(show_all_pets(), headers, tablefmt="grid")
            print(table)

        # Option 2 - Show available pets
        elif choice == "2":
            table = tabulate(get_available_pets(), headers, tablefmt="grid")
            print(table)

        # Option 3 - Show adopted pets
        elif choice == "3":
            table = tabulate(get_adopted_pets(), headers, tablefmt="grid")
            print(table)

        # Option 4 - Add new pet for adoption
        elif choice == "4":
            print("\nAdd a New Pet")
            pet_name = ' '.join(input("Pet name: ").split()).title()


            # Pet species
            while True:
                pet_species = input(
                    "What species is the pet?:\n"
                    "'1' - Dog\n"
                    "'2' - Cat\n"
                    "'3' - Rabbit\n"
                ).strip()
                if pet_species == "1":
                    pet_species = "Dog"
                    break
                elif pet_species == "2":
                    pet_species = "Cat"
                    break
                elif pet_species == "3":
                    pet_species = "Rabbit"
                    break
                else:
                    print("⚠️ Invalid species - Please try again ⚠️")
                    continue

            # Pet gender
            while True:
                pet_gender = input(
                    "Gender:\n"
                    "'1' - Male\n"
                    "'2' - Female\n"
                ).strip()
                if pet_gender == "1":
                    pet_gender = "Male"
                    break
                elif pet_gender == "2":
                    pet_gender = "Female"
                    break
                else:
                    print("⚠️Invalid gender - Please try again ⚠️️")
                    continue

            # Pet age
            while True:
                pet_age = input(
                    "Pet Age:\n"
                    "'1' - 0-1 years\n"
                    "'2' - 1-5 years\n"
                    "'3' - 5-10 years\n"
                    "'4' - 10+ years\n"
                    "'5' - Unknown\n"
                ).strip()
                if pet_age == "1":
                    pet_age = "0-1 years"
                    break
                elif pet_age == "2":
                    pet_age = "1-5 years"
                    break
                elif pet_age == "3":
                    pet_age = "5-10 years"
                    break
                elif pet_age == "4":
                    pet_age = "10+ years"
                    break
                elif pet_age == "5":
                    pet_age = "Unknown"
                    break
                else:
                    print("⚠️Invalid age - Please try again ⚠️")
                    continue

            pet_description = input("Description: ").strip()
            adoption_status = "available"

            # Pet location
            while True:
                location = input(
                    "Location:\n"
                    "'1' - Manchester\n"
                    "'2' - Leeds\n"
                    "'3' - Liverpool\n"
                ).strip()
                if location == "1":
                    location = "Manchester"
                    break
                elif location == "2":
                    location = "Leeds"
                    break
                elif location == "3":
                    location = "Liverpool"
                    break
                else:
                    print("⚠️Invalid location - Please try again ⚠️")
                    continue

            date_added = datetime.datetime.now().strftime("%Y-%m-%d")

            new_pet_dict = {
                "pet_name": pet_name,
                "pet_species": pet_species,
                "pet_gender": pet_gender,
                "pet_age": pet_age,
                "pet_description": pet_description,
                "adoption_status": adoption_status,
                "location": location,
                "date_added": date_added
            }

            response = add_new_pet_db(new_pet_dict)
            print(f"\nAdded {pet_name} to the system!"), response


        # Option 5 - Delete pet
        elif choice == "5":
            while True:
                pet_id = input("\nEnter the ID number of the pet you want to delete: ").strip()

                if not pet_id.isnumeric():
                    print("\n ⚠️Enter a valid ID number ⚠️")
                    continue

                pet_id = int(pet_id)

            # Try to find and delete in one go
                all_pets = show_all_pets()

                for pet in all_pets:
                    if pet[0] == pet_id:
                        print(f"\nDeleted pet: {pet[1]}")
                        delete_pet_by_id(pet_id)
                        break
                else:
                    print("\n⚠️ No pet found with that ID ⚠️")
                break

        # Option 6 - Exit
        elif choice == "6":
            print("Goodbye! 🐕🐈🐇")
            break

        else:
            print("⚠️Invalid choice, please select an option between 1 and 6 ⚠️️")


def run():
    access_pet_adoption_system()


if __name__ == "__main__":
    run()