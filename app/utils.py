import json
import os

# Path to the local vulnerabilities database file
DATA_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "vulnerabilities.json")


def load_vulnerabilities():
    """
    Reads and returns all vulnerabilities from the JSON file.
    Returns an empty list if the file does not exist.
    """
    if not os.path.exists(DATA_FILE):
        return []

    file = open(DATA_FILE, "r", encoding="utf-8")
    data = json.load(file)
    file.close()

    return data
