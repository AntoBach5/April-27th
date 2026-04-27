student_data = {
    "ID1": {"name": "Alice", "age": 20, "grade": "A"},
    "ID2": {"name": "Bob", "age": 22, "grade": "B"},
    "ID3": {"name": "Charlie", "age": 21, "grade": "A"},
    "ID4": {"name": "Diana", "age": 23, "grade": "A"},
    "ID5": {"name": "Charlie", "age": 21, "grade": "A"}
}

result = {}
seen_keys = []

for student_id, details in student_data.items():
    unique_key = (details["name"], details["age"], details["grade"])
    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result[student_id] = details

for k, v in result.items():
    print(k, " : ", v)