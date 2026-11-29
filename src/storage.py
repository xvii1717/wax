import json
import os

file_path = 'crate.json'

#Loads the crate from the crate.json file, or returns an empty crate if the file does not exist
def load_crate():
    if not os.path.exists(file_path):
        crate = []
    else:
        with open(file_path, 'r') as f:
            crate = json.load(f)
    return crate

#Saves the crate to the crate.json file, overwriting any existing data
def save_crate(records):
    with open(file_path, 'w') as f:
        json.dump(records, f, indent=2)

#Adds a record to the crate if it does not already exist, and returns True if the record was added, or False if it already existed
def add_record(record):
    crate = load_crate()
    if record.get('id') in [r.get('id') for r in crate]:
        return False
    crate.append(record)
    save_crate(crate)
    return True

#Removes a record from the crate if it exists, and returns True if the record was removed, or False if it did not exist
def remove_record(record_id):
    crate = load_crate()
    if not any(record.get('id') == record_id for record in crate):
        return False
    crate = [record for record in crate if record['id'] != record_id]
    save_crate(crate)
    return True

