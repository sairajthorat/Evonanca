"""Scenario 1: Data Validation
Task: Write a function validate_data(data) that checks if a list of dictionaries
contains valid integer values for the "age" key. Return a list of invalid entries.
"""


def validate_data(data):
	invalid_entries = []

	for entry in data:
		# Treat missing keys or non-int values as invalid.
		if not isinstance(entry, dict):
			invalid_entries.append(entry)
			continue

		if "age" not in entry or not isinstance(entry.get("age"), int):
			invalid_entries.append(entry)

	return invalid_entries


if __name__ == "__main__":
	sample = [
		{"name": "Alice", "age": 30},
		{"name": "Bob", "age": "25"},
		{"name": "Cara", "age": None},
		{"name": "Dan"},
	]
	print(validate_data(sample))
