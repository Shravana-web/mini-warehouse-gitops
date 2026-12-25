import os

from flask import Flask, jsonify

app = Flask(__name__)

ITEMS = [
    {"id": 1, "name": "Pallet", "stock": 40},
    {"id": 2, "name": "Box", "stock": 250},
    {"id": 3, "name": "Label roll", "stock": 0},
]


@app.get("/")
def home():
    return jsonify(app="mini-warehouse", version=os.getenv("APP_VERSION", "dev"))


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/items")
def list_items():
    return jsonify(ITEMS)


@app.get("/items/<int:item_id>")
def get_item(item_id):
    for item in ITEMS:
        if item["id"] == item_id:
            return jsonify(item)
    return jsonify(error="item not found"), 404
