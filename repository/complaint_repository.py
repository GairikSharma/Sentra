from config.db import complaints_collection

def save_complaint(data):
    complaints_collection.insert_one(data)

def get_all_complaints():
    complaints = list(complaints_collection.find({}, {"_id": 0}))
    return complaints