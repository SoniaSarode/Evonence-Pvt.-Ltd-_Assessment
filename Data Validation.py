def validate_data(data):
    invalid_entries = []
    for entry in data:
        if "age" in entry:
            age_value = entry["age"]
            if not isinstance(age_value, int):
                invalid_entries.append(entry)
        else:
            pass
    return invalid_entries