def clean_pending_records(records):
    # Corrected: Using list comprehension to avoid list mutation during iteration
    return [record for record in records if record.get("status") != "pending"]

if __name__ == "__main__":
    dataset = [
        {"id": 1, "status": "pending"},
        {"id": 2, "status": "pending"},
        {"id": 3, "status": "active"}
    ]
    print("Result:", clean_pending_records(dataset))