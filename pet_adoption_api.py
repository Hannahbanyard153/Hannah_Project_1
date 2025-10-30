"""
This is your server - Flask goes here
"""
from flask import Flask, jsonify, request
from db_utils import (get_all_pet_details_db, get_all_available_pets, get_all_adopted_pets,
                      add_new_pet_db, delete_pet_by_id)

app = Flask(__name__)

@app.route("/pet-adoption", methods=["GET"])
def get_all_pets():
    # return jsonify("TESTING ENDPOINT")
    return jsonify(get_all_pet_details_db())

@app.route("/pet-adoption/available", methods=["GET"])
def get_available_pets():
    return jsonify(get_all_available_pets())

@app.route("/pet-adoption/adopted", methods=["GET"])
def get_adopted_pets():
    return jsonify(get_all_adopted_pets())

@app.route("/pet-adoption/add-new", methods=["POST"])
def add_new_pet():
    new_pet_dict = request.get_json()
    return jsonify(add_new_pet_db(new_pet_dict))

@app.route("/pet-adoption/delete-pet/<int:id>", methods=["DELETE"])
def del_pet_by_id(id):
    return jsonify(delete_pet_by_id(id))

if __name__ == "__main__":
    app.run(debug=True)
